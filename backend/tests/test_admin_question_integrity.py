from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.dialects import postgresql
from sqlalchemy.orm import Session

from app.models.catalog import Question
from tests.test_foundation import client, db_session  # noqa: F401
from tests.test_increment2_admin_catalog import (
    _create_admin_and_student,
)


def test_question_options_preserve_whitespace(
    client,  # noqa: F811
    db_session,  # noqa: F811
):
    _, admin_headers, _ = _create_admin_and_student(db_session)

    topic = client.post(
        "/api/v1/admin/topics",
        headers=admin_headers,
        json={
            "name": "Python Indentation",
            "slug": "python-indentation",
            "description": "Python indentation and whitespace.",
            "display_order": 1,
            "prerequisite_topic_ids": [],
        },
    )
    assert topic.status_code == 201

    created = client.post(
        "/api/v1/admin/questions",
        headers=admin_headers,
        json={
            "topic_id": topic.json()["topic_id"],
            "question_text": "Which option has four spaces?",
            "code_snippet": "    print(123)",
            "option_a": "    print(123)",
            "option_b": "print(123)",
            "option_c": "  Hello World  ",
            "option_d": "None",
            "correct_option": "A",
            "explanation": "Python indentation is important.",
            "difficulty": "BEGINNER",
        },
    )

    assert created.status_code == 201

    question_id = created.json()["question_id"]

    assert created.json()["option_a"] == "    print(123)"
    assert created.json()["option_b"] == "print(123)"
    assert created.json()["option_c"] == "  Hello World  "
    assert created.json()["code_snippet"] == "    print(123)"

    db_session.expire_all()
    question = db_session.get(Question, UUID(question_id))

    assert question is not None
    assert question.option_a == "    print(123)"
    assert question.option_c == "  Hello World  "

    updated = client.put(
        f"/api/v1/admin/questions/{question_id}",
        headers=admin_headers,
        json={
            "option_a": "        print(456)",
            "option_c": "  Python  ",
            "code_snippet": "    print(456)",
        },
    )

    assert updated.status_code == 200
    assert updated.json()["option_a"] == "        print(456)"
    assert updated.json()["option_c"] == "  Python  "

    db_session.expire_all()

    updated_id = UUID(updated.json()["question_id"])
    question = db_session.get(Question, updated_id)

    assert question is not None
    assert question.option_a == "        print(456)"
    assert question.option_c == "  Python  "
    assert question.option_b == "print(123)"
    assert question.code_snippet == "    print(456)"


def test_mid_exam_edit_preserves_original_correct_answer(
    client,  # noqa: F811
    db_session,  # noqa: F811
):
    from app.core.enums import UserRole
    from app.core.security import create_access_token
    from app.models.assessment import Answer

    _, admin_headers, student = _create_admin_and_student(
        db_session
    )

    student_token = create_access_token(
        user_id=student.user_id,
        role=UserRole.STUDENT,
    )
    student_headers = {
        "Authorization": f"Bearer {student_token}"
    }

    topic = client.post(
        "/api/v1/admin/topics",
        headers=admin_headers,
        json={
            "name": "Python Basics",
            "slug": "python-basics",
            "description": "Basic Python concepts.",
            "display_order": 1,
            "prerequisite_topic_ids": [],
        },
    )
    assert topic.status_code == 201

    created = client.post(
        "/api/v1/admin/questions",
        headers=admin_headers,
        json={
            "topic_id": topic.json()["topic_id"],
            "question_text": "What is the result of 2 + 2?",
            "option_a": "4",
            "option_b": "5",
            "option_c": "6",
            "option_d": "7",
            "correct_option": "A",
            "explanation": "Two plus two equals four.",
            "difficulty": "BEGINNER",
        },
    )
    assert created.status_code == 201

    original_id = created.json()["question_id"]

    started = client.get(
        "/api/v1/assessments/questions?test_type=DIAGNOSTIC",
        headers=student_headers,
    )
    assert started.status_code == 200

    packet = started.json()

    assert len(packet["questions"]) == 1
    assert packet["questions"][0]["question_id"] == original_id

    # Admin edits the question during the student's exam.
    edited = client.put(
        f"/api/v1/admin/questions/{original_id}",
        headers=admin_headers,
        json={
            "question_text": "What is the result of 2 + 3?",
            "correct_option": "B",
            "explanation": "Two plus three equals five.",
        },
    )
    assert edited.status_code == 200

    # Student answers the original question correctly.
    submitted = client.post(
        "/api/v1/assessments/submit",
        headers=student_headers,
        json={
            "attempt_id": packet["attempt_id"],
            "test_session_token": packet["test_session_token"],
            "answers": [
                {
                    "question_id": original_id,
                    "selected_option": "A",
                }
            ],
        },
    )
    assert submitted.status_code == 200

    db_session.expire_all()

    answer = db_session.get(
        Answer,
        (
            UUID(packet["attempt_id"]),
            UUID(original_id),
        ),
    )

    assert answer is not None
    assert answer.is_correct is True

    original_question = db_session.get(
        Question, UUID(original_id)
    )

    assert original_question is not None
    assert original_question.correct_option == "A"
    assert original_question.is_active is False

    assert edited.json()["question_id"] != original_id
    assert edited.json()["version"] == 2
    assert edited.json()["previous_question_id"] == original_id


def test_question_updates_reject_superseded_versions_and_serialize_concurrent_edits(
    client,  # noqa: F811
    db_session,  # noqa: F811
    monkeypatch,
):
    _, admin_headers, _ = _create_admin_and_student(db_session)

    topic = client.post(
        "/api/v1/admin/topics",
        headers=admin_headers,
        json={
            "name": "Question Versioning",
            "slug": "question-versioning",
            "description": "Question versioning regression coverage.",
            "display_order": 1,
            "prerequisite_topic_ids": [],
        },
    )
    assert topic.status_code == 201

    created = client.post(
        "/api/v1/admin/questions",
        headers=admin_headers,
        json={
            "topic_id": topic.json()["topic_id"],
            "question_text": "What is 2 + 2?",
            "option_a": "4",
            "option_b": "5",
            "option_c": "6",
            "option_d": "7",
            "correct_option": "A",
            "explanation": "Two plus two equals four.",
            "difficulty": "BEGINNER",
        },
    )
    assert created.status_code == 201
    v1_id = created.json()["question_id"]

    locked_queries = []
    real_scalar = Session.scalar

    def capture_locked_query(self, statement, *args, **kwargs):
        if getattr(statement, "_for_update_arg", None) is not None:
            locked_queries.append(statement)
        return real_scalar(self, statement, *args, **kwargs)

    monkeypatch.setattr(Session, "scalar", capture_locked_query)

    v2 = client.put(
        f"/api/v1/admin/questions/{v1_id}",
        headers=admin_headers,
        json={"question_text": "What is 3 + 2?"},
    )
    assert v2.status_code == 200
    v2_id = v2.json()["question_id"]

    stale_v1_edit = client.put(
        f"/api/v1/admin/questions/{v1_id}",
        headers=admin_headers,
        json={"question_text": "What is 4 + 2?"},
    )
    assert stale_v1_edit.status_code == 409

    # Simulate the serialized outcome: a request waiting on v2's row lock must
    # see the successor created by the first request and reject a sibling v3.
    v3 = client.put(
        f"/api/v1/admin/questions/{v2_id}",
        headers=admin_headers,
        json={"question_text": "What is 5 + 2?"},
    )
    assert v3.status_code == 200

    stale_v2_edit = client.put(
        f"/api/v1/admin/questions/{v2_id}",
        headers=admin_headers,
        json={"question_text": "What is 6 + 2?"},
    )
    assert stale_v2_edit.status_code == 409

    assert locked_queries
    locked_sql = str(locked_queries[0].compile(dialect=postgresql.dialect()))
    assert "FOR UPDATE" in locked_sql

    db_session.expire_all()
    questions = db_session.scalars(select(Question).order_by(Question.version)).all()
    assert [question.version for question in questions] == [1, 2, 3]
    assert [question.previous_question_id for question in questions] == [
        None,
        UUID(v1_id),
        UUID(v2_id),
    ]
    assert db_session.scalar(select(func.count()).select_from(Question)) == 3
