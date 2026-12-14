"""Increment 7 test suite: Doğuş University curriculum registry, tracks, 40Q cap, and TS sync."""

from __future__ import annotations

from collections import Counter
from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.enums import (
    AnswerOption,
    ContentType,
    DifficultyLevel,
    ExperienceLevel,
    LearningGoalPreset,
    MasteryStatus,
    SupportedLanguage,
    UserRole,
)
from app.core.security import create_access_token, hash_password
from app.models.catalog import Question, Topic
from app.models.progress import TopicProgress
from app.models.user import StudentProfile, User
from app.services.assessment_service import DIAGNOSTIC_MAX_QUESTIONS
from scripts.curriculum_seed_catalog import QUESTIONS_DATA, RESOURCES_DATA, TOPICS_DATA
from scripts.dogus.catalog import (
    DOGUS_QUESTIONS_DATA,
    DOGUS_RESOURCES_DATA,
    DOGUS_TOPICS_DATA,
)
from scripts.dogus.course_registry import (
    DOGUS_COURSES,
    PLANNED_CROSS_COURSE_PREREQUISITES,
    course_tracks,
    program_track,
    semester_tracks,
)
from scripts.dogus.export_tracks import DEFAULT_OUTPUT_PATH, render_dogus_tracks_ts
from scripts.seed_data import seed_database
from tests.test_foundation import client, db_session  # noqa: F401


def test_registry_integrity_and_topic_slugs_exist_in_catalog() -> None:
    assert len(DOGUS_COURSES) > 0
    catalog_slugs = {t["slug"] for t in TOPICS_DATA}
    seen_keys: set[str] = set()
    seen_codes: set[str] = set()

    for course in DOGUS_COURSES:
        assert course.track_key not in seen_keys, f"Duplicate track_key: {course.track_key}"
        seen_keys.add(course.track_key)
        assert course.code not in seen_codes, f"Duplicate course code: {course.code}"
        seen_codes.add(course.code)
        assert 1 <= course.semester <= 8
        assert course.ects > 0
        assert course.source_url.startswith("https://obs.dogus.edu.tr/")
        if course.excluded:
            assert course.topic_slugs == ()
        for slug in course.topic_slugs:
            assert slug in catalog_slugs, (
                f"Course {course.code} references unseeded slug '{slug}'"
            )

    planned_by_code = {
        c.code: set(c.planned_topic_slugs) | set(c.topic_slugs) for c in DOGUS_COURSES
    }
    for edge in PLANNED_CROSS_COURSE_PREREQUISITES:
        assert edge.dependent_course != edge.prerequisite_course
        assert edge.dependent_slug != edge.prerequisite_slug
        assert edge.dependent_slug in planned_by_code[edge.dependent_course]
        assert edge.prerequisite_slug in planned_by_code[edge.prerequisite_course]


def test_dogus_topics_resources_and_questions_invariants() -> None:
    res_by_slug: dict[str, list[dict]] = {}
    for res in DOGUS_RESOURCES_DATA:
        res_by_slug.setdefault(res["topic_slug"], []).append(res)

    q_by_slug: dict[str, list[dict]] = {}
    for q in DOGUS_QUESTIONS_DATA:
        q_by_slug.setdefault(q["topic_slug"], []).append(q)

    for topic in DOGUS_TOPICS_DATA:
        slug = topic["slug"]
        assert len(slug) <= 60
        assert slug == slug.lower() and " " not in slug
        assert len(topic["name"]) <= 150
        assert topic["display_order"] >= 1100

        topic_res = res_by_slug.get(slug, [])
        assert len(topic_res) == 7, f"Topic {slug} must have 7 resources, got {len(topic_res)}"
        langs = Counter(r["language"] for r in topic_res)
        assert langs[SupportedLanguage.EN] == 5
        assert langs[SupportedLanguage.TR] == 2
        formats = {r["content_type"] for r in topic_res}
        assert formats == {ContentType.VIDEO, ContentType.ARTICLE, ContentType.EXERCISE}
        diffs = {r["difficulty"] for r in topic_res}
        assert diffs == {
            DifficultyLevel.BEGINNER,
            DifficultyLevel.INTERMEDIATE,
            DifficultyLevel.ADVANCED,
        }

        topic_qs = q_by_slug.get(slug, [])
        assert len(topic_qs) == 6, f"Topic {slug} must have 6 questions, got {len(topic_qs)}"
        q_diffs = Counter(q["difficulty"] for q in topic_qs)
        assert q_diffs[DifficultyLevel.BEGINNER] == 2
        assert q_diffs[DifficultyLevel.INTERMEDIATE] == 2
        assert q_diffs[DifficultyLevel.ADVANCED] == 2


def test_catalog_urls_unique_and_dogus_urls_real_non_placeholder() -> None:
    urls = [r["external_url"] for r in RESOURCES_DATA]
    assert len(urls) == len(set(urls)), "Duplicate external_url detected in RESOURCES_DATA"

    for res in DOGUS_RESOURCES_DATA:
        url = res["external_url"]
        assert url.startswith("https://")
        assert "example.org" not in url.lower()


def test_question_pairs_unique_valid_options_and_non_empty_explanations() -> None:
    pairs = [(q["topic_slug"], q["question_text"]) for q in QUESTIONS_DATA]
    assert len(pairs) == len(set(pairs)), "Duplicate (topic_slug, question_text) in QUESTIONS_DATA"

    valid_opts = {AnswerOption.A, AnswerOption.B, AnswerOption.C, AnswerOption.D}
    for q in QUESTIONS_DATA:
        assert q["correct_option"] in valid_opts
        assert q["explanation"].strip() != ""


def test_full_prerequisite_dag_acyclic_and_no_self_edges() -> None:
    adj: dict[str, list[str]] = {}
    all_slugs = {t["slug"] for t in TOPICS_DATA}
    for topic in TOPICS_DATA:
        slug = topic["slug"]
        for prereq in topic["prereqs"]:
            assert prereq != slug, f"Self-prerequisite on {slug}"
            assert prereq in all_slugs, f"Missing prerequisite {prereq} for {slug}"
        adj[slug] = list(topic["prereqs"])

    state: dict[str, int] = {}  # 0=visiting, 1=visited

    def dfs(node: str) -> None:
        state[node] = 0
        for nxt in adj.get(node, []):
            nxt_state = state.get(nxt)
            assert nxt_state != 0, f"Cycle detected involving {node} -> {nxt}"
            if nxt_state is None:
                dfs(nxt)
        state[node] = 1

    for slug in all_slugs:
        if slug not in state:
            dfs(slug)


def test_seed_database_idempotent_with_dogus_catalog(
    db_session: Session,  # noqa: F811
) -> None:
    first = seed_database(db_session)
    assert first.topics_total == len(TOPICS_DATA)
    assert first.resources_total == len(RESOURCES_DATA)
    assert first.questions_total == len(QUESTIONS_DATA)

    second = seed_database(db_session)
    assert second == first


def test_dogus_course_semester_program_diagnostics_and_40_question_cap(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
) -> None:
    seed_database(db_session)
    student = db_session.scalar(select(User).where(User.email == "student@learnpath.local"))
    admin = User(
        email="test-admin-dogus@learnpath.local",
        password_hash=hash_password("dogus-test-admin-password"),
        role=UserRole.ADMIN.value,
    )
    db_session.add(admin)
    db_session.commit()
    assert student is not None and admin is not None
    headers = {"Authorization": f"Bearer {create_access_token(user_id=student.user_id, role=UserRole.STUDENT)}"}

    # 1. Verify active course tracks (e.g. come411, ita101, and come218 once seeded)
    active_courses = course_tracks()
    assert "come411" in active_courses
    target_course_key = "come218" if "come218" in active_courses else "come411"
    course_res = client.get(
        f"/api/v1/assessments/questions?test_type=DIAGNOSTIC&track={target_course_key}",
        headers=headers,
    )
    assert course_res.status_code == 200
    assert len(course_res.json()["questions"]) == 2 * len(active_courses[target_course_key])
    assert "correct_option" not in course_res.text
    assert "explanation" not in course_res.text

    # 2. Verify active semester track (sem4 once seeded, sem7 in Batch 0)
    active_sems = semester_tracks()
    target_sem_key = "sem4" if "sem4" in active_sems else next(iter(active_sems.keys()))
    sem_res = client.get(
        f"/api/v1/assessments/questions?test_type=DIAGNOSTIC&track={target_sem_key}",
        headers=headers,
    )
    assert sem_res.status_code == 200
    assert len(sem_res.json()["questions"]) == 2 * len(active_sems[target_sem_key])

    # 3. Unknown track returns HTTP 422 with readable message
    bad_res = client.get(
        "/api/v1/assessments/questions?test_type=DIAGNOSTIC&track=nonexistent",
        headers=headers,
    )
    assert bad_res.status_code == 422
    assert "dogus-ce" in bad_res.json()["detail"]

    # 4. Prove deterministic DIAGNOSTIC_MAX_QUESTIONS = 40 cap on `all` and `dogus-ce`
    extra_slugs: list[str] = []
    existing_count = len(TOPICS_DATA)
    needed_extra = max(0, 25 - min(existing_count, len(program_track())))
    for idx in range(needed_extra):
        slug = f"cap-verify-topic-{idx}"
        extra_slugs.append(slug)
        t = Topic(
            name=f"Cap Verify Topic {idx}",
            slug=slug,
            description="Synthetic topic verifying deterministic 40-question diagnostic cap.",
            display_order=9000 + idx,
        )
        db_session.add(t)
        db_session.flush()
        for q_idx, diff in enumerate((DifficultyLevel.BEGINNER, DifficultyLevel.INTERMEDIATE)):
            db_session.add(
                Question(
                    topic_id=t.topic_id,
                    created_by=admin.user_id,
                    question_text=f"Cap verification question {idx}-{q_idx}?",
                    code_snippet=None,
                    option_a="Option A",
                    option_b="Option B",
                    option_c="Option C",
                    option_d="Option D",
                    correct_option="A",
                    explanation="Deterministic cap verification explanation.",
                    difficulty=diff.value,
                    version=1,
                    is_active=True,
                )
            )
    db_session.commit()

    patched_prog = (*program_track(), *extra_slugs)
    with patch("app.services.assessment_service.program_track", return_value=patched_prog):
        all_res_1 = client.get(
            "/api/v1/assessments/questions?test_type=DIAGNOSTIC&track=all",
            headers=headers,
        )
        all_res_2 = client.get(
            "/api/v1/assessments/questions?test_type=DIAGNOSTIC&track=all",
            headers=headers,
        )
        dogus_res = client.get(
            "/api/v1/assessments/questions?test_type=DIAGNOSTIC&track=dogus-ce",
            headers=headers,
        )
        assert all_res_1.status_code == 200
        assert dogus_res.status_code == 200
        assert len(all_res_1.json()["questions"]) == DIAGNOSTIC_MAX_QUESTIONS == 40
        assert len(dogus_res.json()["questions"]) == DIAGNOSTIC_MAX_QUESTIONS == 40
        # Deterministic round-robin selection must produce identical question_id sequences
        assert [q["question_id"] for q in all_res_1.json()["questions"]] == [
            q["question_id"] for q in all_res_2.json()["questions"]
        ]


def test_dogus_goal_recommendations_and_cold_start_honesty(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
) -> None:
    seed_database(db_session)

    dogus_student = User(
        email="dogus-ce-student@learnpath.local",
        password_hash=hash_password("StudentPass123!"),
        role=UserRole.STUDENT.value,
    )
    db_session.add(dogus_student)
    db_session.flush()
    db_session.add(
        StudentProfile(
            student_id=dogus_student.user_id,
            display_name="Doğuş CE Learner",
            learning_goal=LearningGoalPreset.DOGUS_COMPUTER_ENGINEERING.value,
            experience_level=ExperienceLevel.INTERMEDIATE.value,
            preferred_formats=[ContentType.VIDEO.value, ContentType.ARTICLE.value],
            preferred_language=SupportedLanguage.EN.value,
        )
    )
    db_session.commit()

    headers = {
        "Authorization": f"Bearer {create_access_token(user_id=dogus_student.user_id, role=UserRole.STUDENT)}"
    }

    active_courses = course_tracks()
    target_track = "come218" if "come218" in active_courses else "come411"
    first_unit_slug = active_courses[target_track][0]
    first_unit_topic = db_session.scalar(select(Topic).where(Topic.slug == first_unit_slug))
    assert first_unit_topic is not None

    # If target_track == "come218", verify prerequisite gate redirects before COME 107/108 mastery,
    # then master COME 107 + COME 108 so come218-linear-structures is unlocked per Section 8.8.
    if target_track == "come218":
        locked_rec = client.get(
            f"/api/v1/recommendations?strategy=rule_based&topic_id={first_unit_topic.topic_id}",
            headers=headers,
        )
        assert locked_rec.status_code == 200
        assert locked_rec.json()["fallback_applied"] is True
        assert locked_rec.json()["fallback_reason"] == "prerequisite_not_mastered"

        prereq_slugs = (*active_courses["come107"], *active_courses["come108"])
        prereq_topics = db_session.scalars(select(Topic).where(Topic.slug.in_(prereq_slugs))).all()
        for pt in prereq_topics:
            db_session.add(
                TopicProgress(
                    student_id=dogus_student.user_id,
                    topic_id=pt.topic_id,
                    is_manually_completed=False,
                    manually_completed_at=None,
                    latest_score_percent=85.0,
                    mastery_status=MasteryStatus.MASTERED.value,
                )
            )
        db_session.commit()

    pkt = client.get(
        f"/api/v1/assessments/questions?test_type=DIAGNOSTIC&track={target_track}",
        headers=headers,
    ).json()

    # Fail all questions (skipped -> 0%) so first_unit_topic is unlocked & NEEDS_PRACTICE
    sub = client.post(
        "/api/v1/assessments/submit",
        headers=headers,
        json={
            "attempt_id": pkt["attempt_id"],
            "test_session_token": pkt["test_session_token"],
            "answers": [
                {"question_id": q["question_id"], "selected_option": None}
                for q in pkt["questions"]
            ],
        },
    )
    assert sub.status_code == 200

    for strategy in ("rule_based", "cbf", "cf", "hybrid"):
        rec = client.get(
            f"/api/v1/recommendations?strategy={strategy}&limit=5",
            headers=headers,
        )
        assert rec.status_code == 200
        body = rec.json()
        assert len(body["items"]) > 0
        assert body["priority_topics"][0]["topic_id"] == str(first_unit_topic.topic_id)
        if strategy != "cf":
            assert any(it["topic_id"] == str(first_unit_topic.topic_id) for it in body["items"])
        for item in body["items"]:
            assert item["rationale"].strip() != ""
            assert "students like you" not in item["rationale"].lower()
        if strategy in ("cf", "hybrid"):
            assert body["fallback_applied"] is True
            assert body["fallback_reason"] == "cold_start_insufficient_neighbors"


def test_generated_dogus_tracks_ts_is_in_sync_with_registry() -> None:
    assert DEFAULT_OUTPUT_PATH.is_file(), f"Missing generated file: {DEFAULT_OUTPUT_PATH}"
    on_disk = DEFAULT_OUTPUT_PATH.read_text(encoding="utf-8")
    regenerated = render_dogus_tracks_ts()
    assert on_disk == regenerated, (
        "dogusTracks.generated.ts is out of sync with course_registry.py; "
        "re-run `python -m scripts.dogus.export_tracks`."
    )
