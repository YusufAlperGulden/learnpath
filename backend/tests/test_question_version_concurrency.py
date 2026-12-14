"""PostgreSQL regression test for concurrent edits to the same question version."""

from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from uuid import uuid4

import pytest
from fastapi import HTTPException
from sqlalchemy import create_engine, select, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import sessionmaker

from app.core.config import settings
from app.core.database import Base
from app.core.enums import DifficultyLevel, UserRole
from app.models.catalog import Question, Topic
from app.models.user import User
from app.routers.admin_catalog import update_question
from app.schemas.catalog import QuestionUpdate


def test_concurrent_question_edits_create_one_linear_version() -> None:
    if not settings.TEST_DATABASE_URL.startswith("postgresql"):
        pytest.skip("Concurrent row-lock regression requires PostgreSQL.")

    admin_engine = create_engine(
        settings.TEST_DATABASE_URL,
        connect_args={"connect_timeout": 3},
        pool_pre_ping=True,
    )
    try:
        with admin_engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError:
        admin_engine.dispose()
        pytest.skip("PostgreSQL test database is unavailable.")

    schema = f"question_version_race_{uuid4().hex}"
    schema_created = False
    test_engine = None
    try:
        with admin_engine.begin() as connection:
            connection.execute(text(f'CREATE SCHEMA "{schema}"'))
        schema_created = True
        test_engine = create_engine(
            settings.TEST_DATABASE_URL,
            connect_args={
                "connect_timeout": 3,
                "options": f"-csearch_path={schema}",
            },
            pool_pre_ping=True,
        )
        Base.metadata.create_all(bind=test_engine)
        test_sessions = sessionmaker(bind=test_engine, expire_on_commit=False)

        with test_sessions() as db:
            admin = User(
                email=f"question-race-{uuid4().hex}@learnpath.local",
                password_hash="unused",
                role=UserRole.ADMIN.value,
            )
            topic = Topic(
                name="Question Version Race",
                slug=f"question-version-race-{uuid4().hex}",
                description="Concurrent versioning regression fixture.",
                display_order=1,
            )
            db.add_all([admin, topic])
            db.flush()
            question = Question(
                topic_id=topic.topic_id,
                created_by=admin.user_id,
                question_text="Original question",
                option_a="A",
                option_b="B",
                option_c="C",
                option_d="D",
                correct_option="A",
                explanation="Original explanation",
                difficulty=DifficultyLevel.BEGINNER.value,
                version=1,
                is_active=True,
            )
            db.add(question)
            db.commit()
            admin_id = admin.user_id
            question_id = question.question_id

        start = Barrier(2)

        def edit_question(question_text: str) -> tuple[str, int]:
            with test_sessions() as db:
                admin = db.get(User, admin_id)
                assert admin is not None
                start.wait(timeout=10)
                try:
                    result = update_question(
                        question_id=question_id,
                        payload=QuestionUpdate(question_text=question_text),
                        current_admin=admin,
                        db=db,
                    )
                except HTTPException as exc:
                    return "conflict", exc.status_code
                return "updated", result.version

        with ThreadPoolExecutor(max_workers=2) as executor:
            outcomes = list(
                executor.map(
                    edit_question,
                    ("Concurrent edit one", "Concurrent edit two"),
                )
            )

        assert sorted(outcomes) == [("conflict", 409), ("updated", 2)]

        with test_sessions() as db:
            versions = db.scalars(
                select(Question)
                .where(
                    (Question.question_id == question_id)
                    | (Question.previous_question_id == question_id)
                )
                .order_by(Question.version)
            ).all()
            assert [item.version for item in versions] == [1, 2]
            assert [item.is_active for item in versions] == [False, True]
            assert versions[1].previous_question_id == question_id
    finally:
        if test_engine is not None:
            test_engine.dispose()
        if schema_created:
            with admin_engine.begin() as connection:
                connection.execute(text(f'DROP SCHEMA "{schema}" CASCADE'))
        admin_engine.dispose()
