"""TypedDict shapes shared across LearnPath curriculum seed modules."""

from typing import TypedDict

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage


class TopicSeed(TypedDict):
    slug: str
    name: str
    description: str
    display_order: int
    prereqs: list[str]


class ResourceSeed(TypedDict):
    topic_slug: str
    title: str
    description: str
    external_url: str
    content_type: ContentType
    difficulty: DifficultyLevel
    language: SupportedLanguage
    estimated_minutes: int


class QuestionSeed(TypedDict):
    topic_slug: str
    question_text: str
    code_snippet: str | None
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    correct_option: AnswerOption
    explanation: str
    difficulty: DifficultyLevel
