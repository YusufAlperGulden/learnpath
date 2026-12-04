"""Aggregates Doğuş University semester and elective seed modules into unified catalog lists."""

from scripts.dogus import (
    electives,
    electives_ai_theory,
    general_ed_1,
    general_ed_2,
    semester_1,
    semester_2,
    semester_3,
    semester_4,
    semester_5,
    semester_6,
    semester_7,
    semester_8,
)
from scripts.seed_types import QuestionSeed, ResourceSeed, TopicSeed

_MODULES = (
    semester_1,
    semester_2,
    semester_3,
    semester_4,
    semester_5,
    semester_6,
    semester_7,
    semester_8,
    electives,
    electives_ai_theory,
    general_ed_1,
    general_ed_2,
)

DOGUS_TOPICS_DATA: list[TopicSeed] = [
    topic for module in _MODULES for topic in module.TOPICS
]
DOGUS_RESOURCES_DATA: list[ResourceSeed] = [
    resource for module in _MODULES for resource in module.RESOURCES
]
DOGUS_QUESTIONS_DATA: list[QuestionSeed] = [
    question for module in _MODULES for question in module.QUESTIONS
]
