"""Increment 3 test suite: atomic assessments, skipped questions, DAG locks, and rule recommender."""

import time
from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.enums import UserRole
from app.core.security import create_access_token
from app.models.assessment import Answer, TestAttempt
from app.models.catalog import Question, Resource, Topic
from app.models.progress import Feedback
from app.models.user import User
from scripts.seed_data import seed_database
from tests.test_foundation import client, db_session  # noqa: F401


def _auth_headers_for_email(db: Session, email: str, role: UserRole) -> dict[str, str]:
    user = db.scalar(select(User).where(User.email == email))
    assert user is not None
    token = create_access_token(user_id=user.user_id, role=role)
    return {"Authorization": f"Bearer {token}"}


def test_stateless_question_delivery_hides_answers_and_writes_zero_draft_rows(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
) -> None:
    seed_database(db_session)
    student_headers = _auth_headers_for_email(
        db_session, "student@learnpath.local", UserRole.STUDENT
    )

    res = client.get(
        "/api/v1/assessments/questions?test_type=DIAGNOSTIC",
        headers=student_headers,
    )
    assert res.status_code == 200
    body = res.json()
    assert body["test_type"] == "DIAGNOSTIC"
    assert len(body["questions"]) == 48  # 2 stratified questions across 24 topics

    # Strict FR03 check: answer key & explanation must NEVER appear before submission
    raw_text = res.text
    assert "correct_option" not in raw_text
    assert "explanation" not in raw_text

    # Zero draft TestAttempt rows in DB prior to submission
    attempt_count = db_session.scalar(select(func.count()).select_from(TestAttempt))
    assert attempt_count == 0


def test_malformed_or_tampered_submissions_return_422_without_orphan_rows(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
) -> None:
    seed_database(db_session)
    student_headers = _auth_headers_for_email(
        db_session, "student@learnpath.local", UserRole.STUDENT
    )

    packet = client.get(
        "/api/v1/assessments/questions?test_type=DIAGNOSTIC",
        headers=student_headers,
    ).json()

    # 1. Invalid option value 'E' -> HTTP 422
    bad_opt = client.post(
        "/api/v1/assessments/submit",
        headers=student_headers,
        json={
            "attempt_id": packet["attempt_id"],
            "test_session_token": packet["test_session_token"],
            "answers": [
                {"question_id": q["question_id"], "selected_option": "E"}
                for q in packet["questions"]
            ],
        },
    )
    assert bad_opt.status_code == 422

    # 2. Missing question from answers array -> HTTP 422
    partial = client.post(
        "/api/v1/assessments/submit",
        headers=student_headers,
        json={
            "attempt_id": packet["attempt_id"],
            "test_session_token": packet["test_session_token"],
            "answers": [
                {"question_id": q["question_id"], "selected_option": None}
                for q in packet["questions"][:-1]
            ],
        },
    )
    assert partial.status_code == 422

    # 3. Forged attempt_id mismatching signed token -> HTTP 422 (blocks token replay)
    forged_attempt = client.post(
        "/api/v1/assessments/submit",
        headers=student_headers,
        json={
            "attempt_id": str(uuid4()),
            "test_session_token": packet["test_session_token"],
            "answers": [
                {"question_id": q["question_id"], "selected_option": None}
                for q in packet["questions"]
            ],
        },
    )
    assert forged_attempt.status_code == 422

    assert db_session.scalar(select(func.count()).select_from(TestAttempt)) == 0


def test_atomic_submit_skipped_answers_idempotency_mid_exam_edit_and_latency_budget(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
) -> None:
    seed_database(db_session)
    student_headers = _auth_headers_for_email(
        db_session, "student@learnpath.local", UserRole.STUDENT
    )
    admin_headers = _auth_headers_for_email(
        db_session, "admin@learnpath.local", UserRole.ADMIN
    )

    packet = client.get(
        "/api/v1/assessments/questions?test_type=DIAGNOSTIC",
        headers=student_headers,
    ).json()

    # Lookup ground-truth correct options from DB so we can craft exact test scores:
    # - Variables: 2/2 correct -> 100% (MASTERED)
    # - Operators: 0/2 (1 wrong, 1 skipped) -> 0% (NEEDS_PRACTICE)
    # - Remaining topics: skipped (selected_option = None)
    q_models = {
        str(q.question_id): q
        for q in db_session.scalars(select(Question)).all()
    }
    vars_topic = db_session.scalar(select(Topic).where(Topic.slug == "variables"))
    ops_topic = db_session.scalar(select(Topic).where(Topic.slug == "operators"))
    cond_topic = db_session.scalar(select(Topic).where(Topic.slug == "conditionals"))
    assert vars_topic and ops_topic and cond_topic

    # Simulate an admin editing one served question WHILE student is mid-exam
    first_qid = packet["questions"][0]["question_id"]
    admin_edit = client.put(
        f"/api/v1/admin/questions/{first_qid}",
        headers=admin_headers,
        json={"explanation": "Updated explanation while student session is active."},
    )
    assert admin_edit.status_code == 200

    answers_payload = []
    ops_seen = 0
    for q in packet["questions"]:
        qid = q["question_id"]
        model = q_models[qid]
        if model.topic_id == vars_topic.topic_id:
            choice = model.correct_option
        elif model.topic_id == ops_topic.topic_id and ops_seen == 0:
            ops_seen += 1
            choice = "A" if model.correct_option != "A" else "B"  # intentionally wrong
        else:
            choice = None  # intentionally skipped
        answers_payload.append({"question_id": qid, "selected_option": choice})

    submit_body = {
        "attempt_id": packet["attempt_id"],
        "test_session_token": packet["test_session_token"],
        "answers": answers_payload,
    }

    # Measure NFR-05 end-to-end server budget: submit + recommendations < 2.0s
    t0 = time.perf_counter()
    submit_res = client.post(
        "/api/v1/assessments/submit",
        headers=student_headers,
        json=submit_body,
    )
    rec_res = client.get(
        "/api/v1/recommendations?strategy=rule_based&limit=5",
        headers=student_headers,
    )
    elapsed_sec = time.perf_counter() - t0
    assert elapsed_sec < 2.0, f"NFR-05 budget exceeded: {elapsed_sec:.3f}s"

    assert submit_res.status_code == 200
    detail = submit_res.json()
    # 2 correct out of 48 = 4.17%
    assert detail["overall_score_percent"] == 4.17
    assert any(a["is_skipped"] and a["selected_option"] is None for a in detail["answers"])
    assert all("explanation" in a and a["explanation"] for a in detail["answers"])

    # Verify DB stored NULL selected_option & is_correct=False on skipped rows
    skipped_db_rows = db_session.scalars(
        select(Answer).where(
            Answer.attempt_id == detail["attempt_id"]  # type: ignore[arg-type]
            if False
            else Answer.selected_option.is_(None)
        )
    ).all()
    assert len(skipped_db_rows) == 45
    assert all(row.is_correct is False for row in skipped_db_rows)

    # Idempotency check: submitting the exact same payload twice does NOT duplicate TestAttempt
    retry_res = client.post(
        "/api/v1/assessments/submit",
        headers=student_headers,
        json=submit_body,
    )
    assert retry_res.status_code == 200
    assert retry_res.json()["attempt_id"] == detail["attempt_id"]
    assert db_session.scalar(select(func.count()).select_from(TestAttempt)) == 1

    # Verify DAG lock state: Variables is MASTERED -> Operators is UNLOCKED, Conditionals is LOCKED
    assert rec_res.status_code == 200
    rec_data = rec_res.json()
    assert rec_data["strategy_used"] == "rule_based"
    # Operators (0% NEEDS_PRACTICE, unlocked) must be the top priority topic!
    assert rec_data["priority_topics"][0]["topic_id"] == str(ops_topic.topic_id)
    assert len(rec_data["items"]) == 5
    assert all("rationale" in item and len(item["rationale"]) > 20 for item in rec_data["items"])

    # Taking TOPIC_QUIZ on locked Conditionals returns HTTP 403
    locked_quiz = client.get(
        f"/api/v1/assessments/questions?test_type=TOPIC_QUIZ&target_topic_id={cond_topic.topic_id}",
        headers=student_headers,
    )
    assert locked_quiz.status_code == 403

    # Taking TOPIC_QUIZ on unlocked Operators succeeds with 6 questions
    unlocked_quiz = client.get(
        f"/api/v1/assessments/questions?test_type=TOPIC_QUIZ&target_topic_id={ops_topic.topic_id}",
        headers=student_headers,
    )
    assert unlocked_quiz.status_code == 200
    assert len(unlocked_quiz.json()["questions"]) == 6

    # Requesting recommendations on locked Conditionals redirects to unlocked prerequisite Operators!
    locked_rec = client.get(
        f"/api/v1/recommendations?topic_id={cond_topic.topic_id}",
        headers=student_headers,
    ).json()
    assert locked_rec["fallback_applied"] is True
    assert locked_rec["fallback_reason"] == "prerequisite_not_mastered"
    assert [p["topic_id"] for p in locked_rec["priority_topics"]] == [str(ops_topic.topic_id)]


def test_format_relaxation_fallback_when_preferred_format_unavailable(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
) -> None:
    seed_database(db_session)
    student_headers = _auth_headers_for_email(
        db_session, "student@learnpath.local", UserRole.STUDENT
    )

    vars_topic = db_session.scalar(select(Topic).where(Topic.slug == "variables"))
    assert vars_topic is not None

    # In seeded Variables, Turkish ('tr') has VIDEO + EXERCISE, and 0 ARTICLE resources.
    prof_res = client.put(
        "/api/v1/profile",
        headers=student_headers,
        json={
            "display_name": "Turkish Article Learner",
            "learning_goal": "PYTHON_FUNDAMENTALS",
            "experience_level": "BEGINNER",
            "preferred_formats": ["ARTICLE"],
            "preferred_language": "tr",
        },
    )
    assert prof_res.status_code == 200

    rec_res = client.get(
        f"/api/v1/recommendations?topic_id={vars_topic.topic_id}&limit=5",
        headers=student_headers,
    )
    assert rec_res.status_code == 200
    rec_body = rec_res.json()
    assert rec_body["fallback_applied"] is True
    assert rec_body["fallback_reason"] == "preferred_format_relaxed"
    assert len(rec_body["items"]) == 2
    assert all(item["language"] == "tr" for item in rec_body["items"])
    assert all(item["format_fallback_used"] is True for item in rec_body["items"])
    assert all("format relaxation" in item["rationale"] for item in rec_body["items"])


def test_multidisciplinary_track_diagnostics_and_goal_recommendations(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
) -> None:
    seed_database(db_session)
    student_headers = _auth_headers_for_email(
        db_session, "student@learnpath.local", UserRole.STUDENT
    )

    expected_counts = {
        "python": 12,
        "come": 12,
        "networks": 6,
        "matlab": 6,
        "italian": 6,
        "systems": 6,
    }
    for track_key, expected_len in expected_counts.items():
        res = client.get(
            f"/api/v1/assessments/questions?test_type=DIAGNOSTIC&track={track_key}",
            headers=student_headers,
        )
        assert res.status_code == 200
        pkt = res.json()
        assert len(pkt["questions"]) == expected_len

    bad_track = client.get(
        "/api/v1/assessments/questions?test_type=DIAGNOSTIC&track=nonexistent",
        headers=student_headers,
    )
    assert bad_track.status_code == 422

    # Switch student goal to Computer Networks, submit a 6-question Networks diagnostic, and verify
    # recommendations prioritize unlocked Computer Networks resources
    prof = client.put(
        "/api/v1/profile",
        headers=student_headers,
        json={
            "display_name": "Network Engineer",
            "learning_goal": "COMPUTER_NETWORKS",
            "experience_level": "INTERMEDIATE",
            "preferred_formats": ["VIDEO", "EXERCISE"],
            "preferred_language": "en",
        },
    )
    assert prof.status_code == 200

    net_pkt = client.get(
        "/api/v1/assessments/questions?test_type=DIAGNOSTIC&track=networks",
        headers=student_headers,
    ).json()
    q_models = {
        str(q.question_id): q
        for q in db_session.scalars(select(Question)).all()
    }
    osi_topic = db_session.scalar(select(Topic).where(Topic.slug == "net-osi-tcpip"))
    ip_topic = db_session.scalar(select(Topic).where(Topic.slug == "net-ip-routing"))
    assert osi_topic and ip_topic

    net_answers = []
    for q in net_pkt["questions"]:
        model = q_models[q["question_id"]]
        choice = model.correct_option if model.topic_id == osi_topic.topic_id else None
        net_answers.append({"question_id": q["question_id"], "selected_option": choice})

    sub = client.post(
        "/api/v1/assessments/submit",
        headers=student_headers,
        json={
            "attempt_id": net_pkt["attempt_id"],
            "test_session_token": net_pkt["test_session_token"],
            "answers": net_answers,
        },
    )
    assert sub.status_code == 200
    assert len(sub.json()["topic_scores"]) == 3

    cbf_recs = client.get(
        "/api/v1/recommendations?strategy=cbf&limit=5",
        headers=student_headers,
    )
    assert cbf_recs.status_code == 200
    rec_items = cbf_recs.json()["items"]
    assert len(rec_items) == 5
    assert any(it["topic_id"] == str(ip_topic.topic_id) for it in rec_items)


def test_cold_start_goal_prioritizes_selected_track_topics_before_diagnostic(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
) -> None:
    seed_database(db_session)
    student_headers = _auth_headers_for_email(
        db_session, "student@learnpath.local", UserRole.STUDENT
    )

    # Choosing ITALIAN_LANGUAGE on an unassessed learner must surface Italian first
    prof_it = client.put(
        "/api/v1/profile",
        headers=student_headers,
        json={
            "display_name": "Italian Learner",
            "learning_goal": "ITALIAN_LANGUAGE",
            "experience_level": "BEGINNER",
            "preferred_formats": ["VIDEO", "EXERCISE"],
            "preferred_language": "en",
        },
    )
    assert prof_it.status_code == 200

    italian_intro = db_session.scalar(select(Topic).where(Topic.slug == "italian-greetings"))
    assert italian_intro is not None

    lp_it = client.get("/api/v1/learning-path", headers=student_headers).json()
    assert lp_it["recommended_next_topic_id"] == str(italian_intro.topic_id)

    rec_it = client.get(
        "/api/v1/recommendations?strategy=hybrid&limit=5",
        headers=student_headers,
    ).json()
    assert rec_it["priority_topics"][0]["topic_id"] == str(italian_intro.topic_id)
    assert rec_it["items"][0]["topic_id"] == str(italian_intro.topic_id)

    # Choosing SYSTEMS_AND_SQL on an unassessed learner must surface SQL/Linux first
    prof_sys = client.put(
        "/api/v1/profile",
        headers=student_headers,
        json={
            "display_name": "Systems Learner",
            "learning_goal": "SYSTEMS_AND_SQL",
            "experience_level": "INTERMEDIATE",
            "preferred_formats": ["ARTICLE", "EXERCISE"],
            "preferred_language": "en",
        },
    )
    assert prof_sys.status_code == 200

    sql_topic = db_session.scalar(select(Topic).where(Topic.slug == "sql-relational"))
    assert sql_topic is not None

    lp_sys = client.get("/api/v1/learning-path", headers=student_headers).json()
    assert lp_sys["recommended_next_topic_id"] == str(sql_topic.topic_id)

    rec_sys = client.get(
        "/api/v1/recommendations?strategy=cbf&limit=5",
        headers=student_headers,
    ).json()
    assert rec_sys["priority_topics"][0]["topic_id"] == str(sql_topic.topic_id)

    # Choosing COMPUTER_ENGINEERING_CORE surfaces Doğuş COME 211 first
    prof_come = client.put(
        "/api/v1/profile",
        headers=student_headers,
        json={
            "display_name": "COME Student",
            "learning_goal": "COMPUTER_ENGINEERING_CORE",
            "experience_level": "INTERMEDIATE",
            "preferred_formats": ["VIDEO", "ARTICLE"],
            "preferred_language": "en",
        },
    )
    assert prof_come.status_code == 200

    come_discrete = db_session.scalar(
        select(Topic).where(Topic.slug == "come-discrete-structures")
    )
    assert come_discrete is not None

    lp_come = client.get("/api/v1/learning-path", headers=student_headers).json()
    assert lp_come["recommended_next_topic_id"] == str(come_discrete.topic_id)

    rec_come = client.get(
        "/api/v1/recommendations?strategy=rule_based&limit=5",
        headers=student_headers,
    ).json()
    assert rec_come["priority_topics"][0]["topic_id"] == str(come_discrete.topic_id)


def test_popularity_uses_alternate_formats_only_to_fill_spare_slots(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
) -> None:
    seed_database(db_session)
    student = db_session.scalar(select(User).where(User.email == "student@learnpath.local"))
    topic = db_session.scalar(select(Topic).where(Topic.slug == "variables"))
    assert student is not None and topic is not None

    headers = _auth_headers_for_email(db_session, student.email, UserRole.STUDENT)
    profile = client.put(
        "/api/v1/profile",
        headers=headers,
        json={
            "display_name": "Video Learner",
            "learning_goal": "PYTHON_FUNDAMENTALS",
            "experience_level": "BEGINNER",
            "preferred_formats": ["VIDEO"],
            "preferred_language": "en",
        },
    )
    assert profile.status_code == 200

    alternates = db_session.scalars(
        select(Resource).where(
            Resource.topic_id == topic.topic_id,
            Resource.language == "en",
            Resource.content_type != "VIDEO",
        )
    ).all()
    assert len(alternates) >= 3
    db_session.add_all(
        Feedback(student_id=student.user_id, resource_id=resource.resource_id, rating=5)
        for resource in alternates
    )
    db_session.commit()

    response = client.get(
        "/api/v1/recommendations",
        params={"topic_id": str(topic.topic_id), "strategy": "popularity", "limit": 3},
        headers=headers,
    )
    assert response.status_code == 200
    result = response.json()
    assert result["fallback_reason"] == "preferred_format_relaxed"
    assert [item["format_fallback_used"] for item in result["items"]] == [False, False, True]
    assert [item["content_type"] for item in result["items"][:2]] == ["VIDEO", "VIDEO"]
    assert result["items"][2]["resource_id"] == min(str(row.resource_id) for row in alternates)
