"""Doğuş University Computer Engineering (English) curriculum registry and seed modules."""

from scripts.dogus.catalog import (
    DOGUS_QUESTIONS_DATA,
    DOGUS_RESOURCES_DATA,
    DOGUS_TOPICS_DATA,
)
from scripts.dogus.course_registry import (
    DOGUS_COURSES,
    DOGUS_PROGRAM,
    DogusCourse,
    course_tracks,
    program_track,
    semester_tracks,
)

__all__ = [
    "DOGUS_COURSES",
    "DOGUS_PROGRAM",
    "DOGUS_QUESTIONS_DATA",
    "DOGUS_RESOURCES_DATA",
    "DOGUS_TOPICS_DATA",
    "DogusCourse",
    "course_tracks",
    "program_track",
    "semester_tracks",
]
