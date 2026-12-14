"""Increment 2 test suite: DAG cycle updates, soft-deactivation, question versioning, and seed data."""

from datetime import UTC, datetime
from uuid import UUID

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.enums import ResourceProgressStatus, TestType, UserRole
from app.core.security import create_access_token, hash_password, verify_password
from app.models.assessment import Answer, TestAttempt
from app.models.catalog import Question, Resource
from app.models.progress import Feedback, ResourceProgress, SavedResource
from app.models.user import User
from app.services.dag_validator import get_catalog_generation
from scripts.seed_data import seed_database
from tests.test_foundation import client, db_session  # noqa: F401


def _create_admin_and_student(db: Session) -> tuple[User, dict[str, str], User]:
    admin = User(
        email="admin-inc2@learnpath.local",
        password_hash=hash_password("AdminPass123!"),
        role=UserRole.ADMIN.value,
    )
    student = User(
        email="student-inc2@learnpath.local",
        password_hash=hash_password("StudentPass123!"),
        role=UserRole.STUDENT.value,
    )
    db.add_all([admin, student])
    db.commit()
    db.refresh(admin)
    db.refresh(student)

    token = create_access_token(user_id=admin.user_id, role=UserRole.ADMIN)
    return admin, {"Authorization": f"Bearer {token}"}, student


def test_admin_topic_dag_update_cycle_rejection_and_safe_delete(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
) -> None:
    _, admin_headers, _ = _create_admin_and_student(db_session)

    t_vars = client.post(
        "/api/v1/admin/topics",
        headers=admin_headers,
        json={
            "name": "Variables",
            "slug": "variables",
            "description": "Variables and primitive types.",
            "display_order": 1,
            "prerequisite_topic_ids": [],
        },
    ).json()

    t_ops = client.post(
        "/api/v1/admin/topics",
        headers=admin_headers,
        json={
            "name": "Operators",
            "slug": "operators",
            "description": "Arithmetic and boolean operators.",
            "display_order": 2,
            "prerequisite_topic_ids": [t_vars["topic_id"]],
        },
    ).json()

    t_cond = client.post(
        "/api/v1/admin/topics",
        headers=admin_headers,
        json={
            "name": "Conditionals",
            "slug": "conditionals",
            "description": "If, elif, else branching.",
            "display_order": 3,
            "prerequisite_topic_ids": [t_ops["topic_id"]],
        },
    ).json()

    # Attempting to make Variables depend on Conditionals creates Variables -> Conditionals -> Operators -> Variables
    cycle_res = client.put(
        f"/api/v1/admin/topics/{t_vars['topic_id']}",
        headers=admin_headers,
        json={"prerequisite_topic_ids": [t_cond["topic_id"]]},
    )
    assert cycle_res.status_code == 400
    assert "Circular prerequisite" in cycle_res.json()["detail"]

    # Deleting Variables fails with 409 because Operators depends on it
    del_conflict = client.delete(
        f"/api/v1/admin/topics/{t_vars['topic_id']}",
        headers=admin_headers,
    )
    assert del_conflict.status_code == 409

    # Deleting an unreferenced topic succeeds with 204
    t_leaf = client.post(
        "/api/v1/admin/topics",
        headers=admin_headers,
        json={
            "name": "Optional Appendix",
            "slug": "optional-appendix",
            "description": "Standalone optional reading.",
            "display_order": 99,
            "prerequisite_topic_ids": [],
        },
    ).json()
    del_ok = client.delete(
        f"/api/v1/admin/topics/{t_leaf['topic_id']}",
        headers=admin_headers,
    )
    assert del_ok.status_code == 204


def test_resource_crud_duplicate_url_409_and_fk_safe_soft_deactivation(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
) -> None:
    _, admin_headers, student = _create_admin_and_student(db_session)

    topic = client.post(
        "/api/v1/admin/topics",
        headers=admin_headers,
        json={
            "name": "Loops",
            "slug": "loops",
            "description": "For and while iteration.",
            "display_order": 1,
            "prerequisite_topic_ids": [],
        },
    ).json()

    gen_before = get_catalog_generation()

    created = client.post(
        "/api/v1/admin/resources",
        headers=admin_headers,
        json={
            "topic_id": topic["topic_id"],
            "title": "Python Loops Deep Dive",
            "description": "Comprehensive video on for/while loops, break, continue, and range.",
            "external_url": "https://example.org/python-loops-guide",
            "content_type": "VIDEO",
            "difficulty": "BEGINNER",
            "language": "en",
            "estimated_minutes": 18,
        },
    )
    assert created.status_code == 201
    res_data = created.json()
    res_id = res_data["resource_id"]
    assert get_catalog_generation() > gen_before

    # Duplicate URL must return HTTP 409 Conflict
    dup = client.post(
        "/api/v1/admin/resources",
        headers=admin_headers,
        json={
            "topic_id": topic["topic_id"],
            "title": "Duplicate URL Attempt",
            "description": "Another description trying to reuse the exact same external URL.",
            "external_url": "https://example.org/python-loops-guide",
            "content_type": "ARTICLE",
            "difficulty": "INTERMEDIATE",
            "language": "en",
            "estimated_minutes": 12,
        },
    )
    assert dup.status_code == 409
    assert "Duplicate URL" in dup.json()["detail"]

    # Attach student bookmark, resource progress, and rating to verify FK preservation
    resource_orm = db_session.scalar(
        select(Resource).where(Resource.resource_id == res_data["resource_id"])  # type: ignore[arg-type]
        if False
        else select(Resource)
    )
    assert resource_orm is not None
    db_session.add_all(
        [
            SavedResource(student_id=student.user_id, resource_id=resource_orm.resource_id),
            ResourceProgress(
                student_id=student.user_id,
                resource_id=resource_orm.resource_id,
                status=ResourceProgressStatus.OPENED.value,
            ),
            Feedback(
                student_id=student.user_id,
                resource_id=resource_orm.resource_id,
                rating=5,
                comment="Very clear explanation!",
            ),
        ]
    )
    db_session.commit()

    # DELETE soft-deactivates (is_active=False) without breaking student history
    deact = client.delete(f"/api/v1/admin/resources/{res_id}", headers=admin_headers)
    assert deact.status_code == 200
    assert deact.json()["is_active"] is False

    active_list = client.get(
        "/api/v1/admin/resources?is_active=true",
        headers=admin_headers,
    ).json()
    assert len(active_list) == 0

    assert (
        db_session.get(SavedResource, (student.user_id, resource_orm.resource_id)) is not None
    )
    assert (
        db_session.get(ResourceProgress, (student.user_id, resource_orm.resource_id)) is not None
    )
    assert (
        db_session.scalar(
            select(Feedback).where(Feedback.resource_id == resource_orm.resource_id)
        )
        is not None
    )

    # Reactivate via PATCH /status
    react = client.patch(
        f"/api/v1/admin/resources/{res_id}/status",
        headers=admin_headers,
        json={"is_active": True},
    )
    assert react.status_code == 200
    assert react.json()["is_active"] is True


def test_question_versioning_preserves_historical_answers_on_edit(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
) -> None:
    _, admin_headers, student = _create_admin_and_student(db_session)

    topic = client.post(
        "/api/v1/admin/topics",
        headers=admin_headers,
        json={
            "name": "Functions",
            "slug": "functions",
            "description": "Parameters, return values, and scope.",
            "display_order": 1,
            "prerequisite_topic_ids": [],
        },
    ).json()

    # 1. Create v1 question
    q_create = client.post(
        "/api/v1/admin/questions",
        headers=admin_headers,
        json={
            "topic_id": topic["topic_id"],
            "question_text": "What does a function without a return statement return?",
            "code_snippet": "def noop():\n    pass",
            "option_a": "0",
            "option_b": "None",
            "option_c": "False",
            "option_d": "''",
            "correct_option": "B",
            "explanation": "Functions without an explicit return value implicitly return None.",
            "difficulty": "BEGINNER",
        },
    )
    assert q_create.status_code == 201
    v1_id = q_create.json()["question_id"]
    assert q_create.json()["version"] == 1
    assert q_create.json()["is_answered"] is False

    # 2. Editing before any student answers creates v2
    first_edit = client.put(
        f"/api/v1/admin/questions/{v1_id}",
        headers=admin_headers,
        json={"question_text": "What value does `noop()` return in Python?"},
    )
    assert first_edit.status_code == 200
    v2_id = first_edit.json()["question_id"]
    assert v2_id != v1_id
    assert first_edit.json()["version"] == 2
    assert first_edit.json()["previous_question_id"] == v1_id
    assert first_edit.json()["is_active"] is True
    assert first_edit.json()["is_answered"] is False

    # Status-only updates retain the same version and question ID.
    deactivated = client.put(
        f"/api/v1/admin/questions/{v2_id}",
        headers=admin_headers,
        json={"is_active": False},
    )
    assert deactivated.status_code == 200
    assert deactivated.json()["question_id"] == v2_id
    assert deactivated.json()["version"] == 2
    reactivated = client.put(
        f"/api/v1/admin/questions/{v2_id}",
        headers=admin_headers,
        json={"is_active": True},
    )
    assert reactivated.status_code == 200
    assert reactivated.json()["question_id"] == v2_id
    assert reactivated.json()["version"] == 2

    # A substantive edit to superseded v1 must not create another v2 branch.
    stale_edit = client.put(
        f"/api/v1/admin/questions/{v1_id}",
        headers=admin_headers,
        json={"question_text": "A later edit to the obsolete version."},
    )
    assert stale_edit.status_code == 409
    lineage_after_stale_edit = client.get(
        f"/api/v1/admin/questions/{v1_id}/lineage",
        headers=admin_headers,
    )
    assert [item["version"] for item in lineage_after_stale_edit.json()] == [1, 2]
    assert [item["is_active"] for item in lineage_after_stale_edit.json()] == [False, True]

    # 3. Record a student TestAttempt + Answer referencing v2
    v2_orm = db_session.scalar(
        select(Question).where(Question.question_id == UUID(v2_id))
    )
    assert v2_orm is not None
    attempt = TestAttempt(
        student_id=student.user_id,
        test_type=TestType.DIAGNOSTIC.value,
        target_topic_id=None,
        overall_score_percent=100.0,
        started_at=datetime.now(UTC),
    )
    db_session.add(attempt)
    db_session.flush()
    db_session.add(
        Answer(
            attempt_id=attempt.attempt_id,
            question_id=v2_orm.question_id,
            selected_option="B",
            is_correct=True,
        )
    )
    db_session.commit()

    # 4. Editing answered v2 preserves it and creates v3
    versioned = client.put(
        f"/api/v1/admin/questions/{v2_id}",
        headers=admin_headers,
        json={
            "question_text": "What does `noop()` return when called?",
            "correct_option": "C",
            "option_b": "0",
            "option_c": "None",
        },
    )
    assert versioned.status_code == 200
    v3_body = versioned.json()
    assert v3_body["question_id"] not in (v1_id, v2_id)
    assert v3_body["version"] == 3
    assert v3_body["previous_question_id"] == v2_id
    assert v3_body["is_active"] is True
    assert v3_body["is_answered"] is False
    assert v3_body["correct_option"] == "C"

    # Verify historical v2 row & student Answer were NOT mutated
    db_session.expire_all()
    v2_after = db_session.get(Question, v2_orm.question_id)
    assert v2_after is not None
    assert v2_after.is_active is False
    assert v2_after.version == 2
    assert v2_after.correct_option == "B"
    assert v2_after.question_text == "What value does `noop()` return in Python?"

    historical_answer = db_session.get(
        Answer, (attempt.attempt_id, v2_orm.question_id)
    )
    assert historical_answer is not None
    assert historical_answer.selected_option == "B"
    assert historical_answer.is_correct is True

    # 5. Lineage endpoint returns [v1, v2, v3] in chronological order
    lineage_res = client.get(
        f"/api/v1/admin/questions/{v1_id}/lineage",
        headers=admin_headers,
    )
    assert lineage_res.status_code == 200
    lineage_items = lineage_res.json()
    assert [item["version"] for item in lineage_items] == [1, 2, 3]
    assert lineage_items[0]["is_answered"] is False
    assert lineage_items[1]["is_answered"] is True
    assert lineage_items[2]["is_answered"] is False


def test_expanded_curriculum_seed_is_complete_and_idempotent(
    db_session: Session,  # noqa: F811
) -> None:
    first_run = seed_database(db_session)
    assert first_run.topics_total == 372
    assert first_run.resources_total == 2616
    assert first_run.questions_total == 2238
    assert first_run.admin_email is None

    # Running a second time must be 100% idempotent with zero duplicate rows
    second_run = seed_database(db_session)
    assert second_run.topics_total == 372
    assert second_run.resources_total == 2616
    assert second_run.questions_total == 2238
    assert second_run.admin_email is None


def test_admin_bootstrap_promotes_only_an_existing_account_and_disables_legacy_admin(
    db_session: Session,  # noqa: F811
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    legacy_admin = User(
        email="admin@learnpath.local",
        password_hash=hash_password("legacy-password-for-test"),
        role=UserRole.ADMIN.value,
    )
    target_user = User(
        email="owner@example.com",
        password_hash=hash_password("test-user-password"),
        role=UserRole.STUDENT.value,
    )
    db_session.add_all([legacy_admin, target_user])
    db_session.commit()

    monkeypatch.setattr(settings, "BOOTSTRAP_ADMIN_EMAIL", "missing@example.com")
    with pytest.raises(ValueError, match="existing registered account"):
        seed_database(db_session)

    assert legacy_admin.role == UserRole.ADMIN.value

    monkeypatch.setattr(settings, "BOOTSTRAP_ADMIN_EMAIL", " Owner@Example.com ")
    summary = seed_database(db_session)
    db_session.refresh(legacy_admin)
    db_session.refresh(target_user)

    assert summary.admin_email == target_user.email
    assert target_user.role == UserRole.ADMIN.value
    assert legacy_admin.role == UserRole.STUDENT.value
    assert not verify_password("legacy-password-for-test", legacy_admin.password_hash)

    monkeypatch.setattr(settings, "BOOTSTRAP_ADMIN_EMAIL", "owner@example.com")
    repeated = seed_database(db_session)
    assert repeated.admin_email == target_user.email
    assert repeated.questions_total == summary.questions_total
