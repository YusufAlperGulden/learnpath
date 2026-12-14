from uuid import UUID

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


def test_competing_question_edits_only_create_one_next_version(
    client,  # noqa: F811
    db_session,  # noqa: F811
    monkeypatch,
):
    from sqlalchemy.dialects import postgresql

    _, admin_headers, _ = _create_admin_and_student(db_session)

    topic = client.post(
        "/api/v1/admin/topics",
        headers=admin_headers,
        json={
            "name": "Concurrency Basics",
            "slug": "concurrency-basics",
            "description": "Questions about concurrent updates.",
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
            "question_text": "Which value is first?",
            "option_a": "A",
            "option_b": "B",
            "option_c": "C",
            "option_d": "D",
            "correct_option": "A",
            "explanation": "A is first.",
            "difficulty": "BEGINNER",
        },
    )
    assert created.status_code == 201
    original_id = created.json()["question_id"]

    original_scalar = db_session.scalar
    question_queries = []

    def capture_question_query(statement, *args, **kwargs):
        if (
            statement.column_descriptions
            and statement.column_descriptions[0].get("entity") is Question
        ):
            question_queries.append(statement)
        return original_scalar(statement, *args, **kwargs)

    monkeypatch.setattr(db_session, "scalar", capture_question_query)

    first_edit = client.put(
        f"/api/v1/admin/questions/{original_id}",
        headers=admin_headers,
        json={"question_text": "Which value is now first?"},
    )
    competing_edit = client.put(
        f"/api/v1/admin/questions/{original_id}",
        headers=admin_headers,
        json={"question_text": "Which value is second?"},
    )

    assert first_edit.status_code == 200
    assert first_edit.json()["version"] == 2
    assert any(
        "FOR UPDATE" in str(statement.compile(dialect=postgresql.dialect()))
        for statement in question_queries
    )
    assert competing_edit.status_code == 409

    versions = db_session.query(Question).filter(
        Question.previous_question_id == UUID(original_id)
    )
    assert versions.count() == 1
    assert versions.one().question_text == "Which value is now first?"

def test_superseded_question_version_cannot_be_edited_or_reactivated(
    client,  # noqa: F811
    db_session,  # noqa: F811
):
    _, admin_headers, _ = _create_admin_and_student(db_session)

    topic = client.post(
        "/api/v1/admin/topics",
        headers=admin_headers,
        json={
            "name": "Version History",
            "slug": "version-history",
            "description": "Questions with immutable version history.",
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
            "question_text": "Which version is first?",
            "option_a": "A",
            "option_b": "B",
            "option_c": "C",
            "option_d": "D",
            "correct_option": "A",
            "explanation": "A is first.",
            "difficulty": "BEGINNER",
        },
    )
    assert created.status_code == 201
    v1_id = created.json()["question_id"]

    v2 = client.put(
        f"/api/v1/admin/questions/{v1_id}",
        headers=admin_headers,
        json={"question_text": "Which version is second?"},
    )
    assert v2.status_code == 200
    v2_id = v2.json()["question_id"]

    v3 = client.put(
        f"/api/v1/admin/questions/{v2_id}",
        headers=admin_headers,
        json={"question_text": "Which version is third?"},
    )
    assert v3.status_code == 200

    stale_edit = client.put(
        f"/api/v1/admin/questions/{v1_id}",
        headers=admin_headers,
        json={"question_text": "A stale sibling version"},
    )
    stale_reactivation = client.put(
        f"/api/v1/admin/questions/{v1_id}",
        headers=admin_headers,
        json={"is_active": True},
    )

    assert stale_edit.status_code == 409
    assert stale_reactivation.status_code == 409

    db_session.expire_all()
    versions = db_session.query(Question).order_by(Question.version).all()
    assert [(question.version, question.is_active) for question in versions] == [
        (1, False),
        (2, False),
        (3, True),
    ]
    assert [question.previous_question_id for question in versions] == [
        None,
        UUID(v1_id),
        UUID(v2_id),
    ]
