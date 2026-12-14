"""Idempotent seed runner for LearnPath curriculum DAG, curated resources, questions, and demo users."""

from dataclasses import dataclass
from secrets import token_urlsafe

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import SessionLocal
from app.core.enums import (
    ContentType,
    ExperienceLevel,
    SupportedLanguage,
    UserRole,
)
from app.core.logging_config import configure_logging, get_logger
from app.core.security import hash_password
from app.models.catalog import Question, Resource, Topic, TopicPrerequisite
from app.models.user import StudentProfile, User
from scripts.curriculum_seed_catalog import QUESTIONS_DATA, RESOURCES_DATA, TOPICS_DATA

logger = get_logger("seed")


@dataclass(frozen=True, slots=True)
class SeedSummary:
    topics_total: int
    resources_total: int
    questions_total: int
    admin_email: str | None
    demo_student_email: str


LEGACY_ADMIN_EMAIL = "admin@learnpath.local"


def seed_database(
    db: Session,
    *,
    bootstrap_admin_email: str | None = None,
) -> SeedSummary:
    """Seeds the catalog and demo student; promotes only an explicitly configured account."""
    configured_email = (
        settings.BOOTSTRAP_ADMIN_EMAIL
        if bootstrap_admin_email is None
        else bootstrap_admin_email
    )
    normalized_email = (configured_email or "").strip().lower() or None
    if normalized_email == LEGACY_ADMIN_EMAIL:
        raise ValueError("BOOTSTRAP_ADMIN_EMAIL cannot target the legacy demo account.")

    admin = None
    if normalized_email is not None:
        admin = db.scalar(
            select(User).where(func.lower(User.email) == normalized_email)
        )
        if admin is None:
            raise ValueError(
                "BOOTSTRAP_ADMIN_EMAIL must match an existing registered account."
            )

    legacy_admin = db.scalar(
        select(User).where(func.lower(User.email) == LEGACY_ADMIN_EMAIL)
    )
    if (
        legacy_admin is not None
        and legacy_admin is not admin
        and legacy_admin.role == UserRole.ADMIN.value
    ):
        legacy_admin.role = UserRole.STUDENT.value
        legacy_admin.password_hash = hash_password(token_urlsafe(32))
        logger.info("Disabled the legacy demo admin account.")

    if admin is not None and admin.role != UserRole.ADMIN.value:
        admin.role = UserRole.ADMIN.value
        logger.info("Promoted the configured admin account.")

    if admin is None:
        admin = db.scalar(
            select(User)
            .where(User.role == UserRole.ADMIN.value)
            .order_by(User.created_at, User.user_id)
        )

    demo_student = db.scalar(select(User).where(User.email == "student@learnpath.local"))

    if demo_student is None:
        demo_student = User(
            email="student@learnpath.local",
            password_hash=hash_password("StudentPass123!"),
            role=UserRole.STUDENT.value,
        )
        db.add(demo_student)
        db.flush()
        db.add(
            StudentProfile(
                student_id=demo_student.user_id,
                display_name="Demo Python Learner",
                learning_goal="PYTHON_FUNDAMENTALS",
                experience_level=ExperienceLevel.BEGINNER.value,
                preferred_formats=[ContentType.VIDEO.value, ContentType.EXERCISE.value],
                preferred_language=SupportedLanguage.EN.value,
            )
        )
        db.flush()
        logger.info("Created default student account: student@learnpath.local")

    existing_topics_cnt = db.scalar(select(func.count()).select_from(Topic)) or 0
    existing_resources_cnt = db.scalar(select(func.count()).select_from(Resource)) or 0
    existing_questions_cnt = db.scalar(select(func.count()).select_from(Question)) or 0

    if (
        existing_topics_cnt >= len(TOPICS_DATA)
        and existing_resources_cnt >= len(RESOURCES_DATA)
        and existing_questions_cnt >= len(QUESTIONS_DATA)
    ):
        db.commit()
        return SeedSummary(
            topics_total=int(existing_topics_cnt),
            resources_total=int(existing_resources_cnt),
            questions_total=int(existing_questions_cnt),
            admin_email=admin.email if admin is not None else None,
            demo_student_email=demo_student.email,
        )

    catalog_owner = admin or demo_student

    topics_by_slug: dict[str, Topic] = {}
    for item in TOPICS_DATA:
        topic = db.scalar(select(Topic).where(Topic.slug == item["slug"]))
        if topic is None:
            topic = Topic(
                name=item["name"],
                slug=item["slug"],
                description=item["description"],
                display_order=item["display_order"],
            )
            db.add(topic)
            db.flush()
        else:
            topic.name = item["name"]
            topic.description = item["description"]
            topic.display_order = item["display_order"]
        topics_by_slug[item["slug"]] = topic

    for item in TOPICS_DATA:
        topic = topics_by_slug[item["slug"]]
        for prereq_slug in item["prereqs"]:
            prereq_topic = topics_by_slug[prereq_slug]
            exists = db.get(
                TopicPrerequisite,
                (topic.topic_id, prereq_topic.topic_id),
            )
            if exists is None:
                db.add(
                    TopicPrerequisite(
                        topic_id=topic.topic_id,
                        prerequisite_topic_id=prereq_topic.topic_id,
                    )
                )

    existing_urls = set(db.scalars(select(Resource.external_url)).all())
    for res in RESOURCES_DATA:
        if res["external_url"] not in existing_urls:
            db.add(
                Resource(
                    topic_id=topics_by_slug[res["topic_slug"]].topic_id,
                    created_by=catalog_owner.user_id,
                    title=res["title"],
                    description=res["description"],
                    external_url=res["external_url"],
                    content_type=res["content_type"].value,
                    difficulty=res["difficulty"].value,
                    language=res["language"].value,
                    estimated_minutes=res["estimated_minutes"],
                    is_active=True,
                )
            )
            existing_urls.add(res["external_url"])

    existing_questions = {
        (q.topic_id, q.question_text)
        for q in db.scalars(select(Question)).all()
    }
    for q in QUESTIONS_DATA:
        target_topic_id = topics_by_slug[q["topic_slug"]].topic_id
        if (target_topic_id, q["question_text"]) not in existing_questions:
            db.add(
                Question(
                    topic_id=target_topic_id,
                    created_by=catalog_owner.user_id,
                    question_text=q["question_text"],
                    code_snippet=q["code_snippet"],
                    option_a=q["option_a"],
                    option_b=q["option_b"],
                    option_c=q["option_c"],
                    option_d=q["option_d"],
                    correct_option=q["correct_option"].value,
                    explanation=q["explanation"],
                    difficulty=q["difficulty"].value,
                    version=1,
                    is_active=True,
                )
            )
            existing_questions.add((target_topic_id, q["question_text"]))

    db.commit()

    total_topics = len(db.scalars(select(Topic.topic_id)).all())
    total_resources = len(db.scalars(select(Resource.resource_id)).all())
    total_questions = len(db.scalars(select(Question.question_id)).all())

    logger.info(
        "Seed complete: topics=%d resources=%d questions=%d",
        total_topics,
        total_resources,
        total_questions,
    )
    return SeedSummary(
        topics_total=total_topics,
        resources_total=total_resources,
        questions_total=total_questions,
        admin_email=admin.email if admin is not None else None,
        demo_student_email=demo_student.email,
    )


def run_seed() -> SeedSummary:
    configure_logging()
    with SessionLocal() as db:
        return seed_database(db)


if __name__ == "__main__":
    run_seed()
