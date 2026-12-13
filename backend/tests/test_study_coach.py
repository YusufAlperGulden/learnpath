"""Tests for optional, evidence-grounded Study Coach feedback."""

import json
from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

import httpx
import pytest
from fastapi.testclient import TestClient
from pydantic import SecretStr
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.enums import UserRole
from app.core.security import create_access_token
from app.models.assessment import Answer, TestAttempt, TopicScore
from app.models.catalog import Question, Resource, Topic
from app.models.progress import Feedback, ResourceProgress
from app.models.user import User
from scripts.seed_data import seed_database
from tests.test_foundation import client, db_session  # noqa: F401


def _create_attempt_fixture(db: Session) -> tuple[User, UUID, str, str]:
    seed_database(db)
    student = db.scalar(select(User).where(User.email == "student@learnpath.local"))
    topic = db.scalar(select(Topic).where(Topic.slug == "variables"))
    assert student is not None and topic is not None
    questions = db.scalars(
        select(Question)
        .where(Question.topic_id == topic.topic_id, Question.is_active.is_(True))
        .order_by(Question.question_id)
        .limit(3)
    ).all()
    resources = db.scalars(
        select(Resource)
        .where(Resource.topic_id == topic.topic_id, Resource.is_active.is_(True))
        .order_by(Resource.resource_id)
        .limit(2)
    ).all()
    assert len(questions) == 3 and len(resources) == 2

    now = datetime.now(UTC)
    previous_attempt = TestAttempt(
        attempt_id=uuid4(),
        student_id=student.user_id,
        test_type="TOPIC_QUIZ",
        target_topic_id=topic.topic_id,
        overall_score_percent=25.0,
        started_at=now - timedelta(days=2, minutes=5),
        submitted_at=now - timedelta(days=2),
    )
    current_attempt = TestAttempt(
        attempt_id=uuid4(),
        student_id=student.user_id,
        test_type="TOPIC_QUIZ",
        target_topic_id=topic.topic_id,
        overall_score_percent=33.33,
        started_at=now - timedelta(minutes=5),
        submitted_at=now,
    )
    db.add_all([previous_attempt, current_attempt])
    db.flush()
    db.add_all(
        [
            TopicScore(
                attempt_id=previous_attempt.attempt_id,
                topic_id=topic.topic_id,
                correct_count=1,
                question_count=4,
                score_percent=25.0,
            ),
            TopicScore(
                attempt_id=current_attempt.attempt_id,
                topic_id=topic.topic_id,
                correct_count=1,
                question_count=3,
                score_percent=33.33,
            ),
        ]
    )
    wrong_option = next(
        option for option in ("A", "B", "C", "D") if option != questions[1].correct_option
    )
    db.add_all(
        [
            Answer(
                attempt_id=current_attempt.attempt_id,
                question_id=questions[0].question_id,
                selected_option=questions[0].correct_option,
                is_correct=True,
            ),
            Answer(
                attempt_id=current_attempt.attempt_id,
                question_id=questions[1].question_id,
                selected_option=wrong_option,
                is_correct=False,
            ),
            Answer(
                attempt_id=current_attempt.attempt_id,
                question_id=questions[2].question_id,
                selected_option=None,
                is_correct=False,
            ),
            ResourceProgress(
                student_id=student.user_id,
                resource_id=resources[0].resource_id,
                status="COMPLETED",
                first_opened_at=now - timedelta(days=1),
                completed_at=now - timedelta(days=1),
                last_accessed_at=now - timedelta(days=1),
            ),
            ResourceProgress(
                student_id=student.user_id,
                resource_id=resources[1].resource_id,
                status="OPENED",
                first_opened_at=now - timedelta(hours=12),
                last_accessed_at=now - timedelta(hours=12),
            ),
            Feedback(
                student_id=student.user_id,
                resource_id=resources[0].resource_id,
                rating=4,
                comment="This private comment must not be sent to Gemini.",
                created_at=now - timedelta(days=1),
            ),
        ]
    )
    db.commit()
    token = create_access_token(user_id=student.user_id, role=UserRole.STUDENT)
    return student, current_attempt.attempt_id, token, questions[0].question_text


def test_study_coach_uses_deterministic_feedback_without_api_key(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _, attempt_id, token, _ = _create_attempt_fixture(db_session)
    monkeypatch.setattr(settings, "GEMINI_API_KEY", None)

    response = client.post(
        f"/api/v1/assessments/attempts/{attempt_id}/study-coach",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["provider"] == "deterministic"
    assert "not configured" in body["notice"]
    topic_insight = next(item for item in body["insights"] if item["topic_name"] == "Variables & Data Types")
    assert "33.3%" in topic_insight["evidence"]
    assert "1 incorrect, 1 skipped" in topic_insight["evidence"]
    assert "25.0%" in topic_insight["evidence"]
    activity_insight = next(item for item in body["insights"] if item["topic_name"] is None)
    assert "1 resource(s) were marked completed" in activity_insight["evidence"]
    assert "average recorded resource rating is 4.0/5" in activity_insight["evidence"]


def test_study_coach_sends_only_aggregated_metrics_and_keeps_evidence_server_computed(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _, attempt_id, token, question_text = _create_attempt_fixture(db_session)
    monkeypatch.setattr(settings, "GEMINI_API_KEY", SecretStr("unit-test-key"))
    captured: dict[str, object] = {}

    def fake_post(url: str, **kwargs: object) -> httpx.Response:
        captured["url"] = url
        captured["kwargs"] = kwargs
        request_body = kwargs["json"]
        prompt = request_body["contents"][0]["parts"][0]["text"]
        metrics = json.loads(prompt.split("Input metrics: ", maxsplit=1)[1])
        generated = {
            "observations": [
                {
                    "id": item["id"],
                    "observation": "Your latest result is below the mastery threshold.",
                    "next_step": "Review missed explanations and retry this topic.",
                }
                for item in metrics
            ]
        }
        return httpx.Response(
            200,
            json={
                "candidates": [
                    {"content": {"parts": [{"text": json.dumps(generated)}]}}
                ]
            },
            request=httpx.Request("POST", url),
        )

    monkeypatch.setattr("app.services.study_coach_service.httpx.post", fake_post)
    response = client.post(
        f"/api/v1/assessments/attempts/{attempt_id}/study-coach",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["provider"] == "gemini"
    assert body["insights"][0]["observation"] == (
        "Your latest result is below the mastery threshold."
    )
    assert "33.3%" in body["insights"][0]["evidence"]
    request_body = captured["kwargs"]["json"]
    prompt = request_body["contents"][0]["parts"][0]["text"]
    assert question_text not in prompt
    assert "private comment" not in prompt
    assert "student@learnpath.local" not in prompt
    assert captured["kwargs"]["headers"]["x-goog-api-key"] == "unit-test-key"


def test_study_coach_falls_back_when_gemini_returns_unexpected_facts(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _, attempt_id, token, _ = _create_attempt_fixture(db_session)
    monkeypatch.setattr(settings, "GEMINI_API_KEY", SecretStr("unit-test-key"))

    def fake_post(url: str, **kwargs: object) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                "candidates": [
                    {
                        "content": {
                            "parts": [
                                {
                                    "text": json.dumps(
                                        {
                                            "observations": [
                                                {
                                                    "id": "invented_fact",
                                                    "observation": "Unsupported claim.",
                                                    "next_step": "Unsupported recommendation.",
                                                }
                                            ]
                                        }
                                    )
                                }
                            ]
                        }
                    }
                ]
            },
            request=httpx.Request("POST", url),
        )

    monkeypatch.setattr("app.services.study_coach_service.httpx.post", fake_post)
    response = client.post(
        f"/api/v1/assessments/attempts/{attempt_id}/study-coach",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["provider"] == "deterministic"
    assert "below the 70% mastery threshold" in body["insights"][0]["observation"]


def test_study_coach_does_not_expose_another_or_missing_attempt(
    client: TestClient,  # noqa: F811
    db_session: Session,  # noqa: F811
) -> None:
    _, _, token, _ = _create_attempt_fixture(db_session)

    response = client.post(
        f"/api/v1/assessments/attempts/{uuid4()}/study-coach",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 404
