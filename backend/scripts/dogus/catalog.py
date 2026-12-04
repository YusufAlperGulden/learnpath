"""Aggregates Doğuş University semester and elective seed modules into unified catalog lists."""

from scripts.dogus import (
    electives,
    electives_ai_theory,
    electives_dep_a1,
    electives_dep_a2,
    electives_dep_a3,
    electives_dep_a4,
    electives_dep_b1,
    electives_dep_b2,
    electives_dep_b3,
    electives_dep_b4,
    electives_fac_c1,
    electives_fac_c2,
    electives_fac_c3,
    electives_fac_c4,
    electives_fac_d1,
    electives_fac_d2,
    electives_fac_d3,
    electives_fac_d4,
    electives_fac_e1,
    electives_fac_e2,
    electives_fac_e3,
    electives_fac_e4,
    electives_fac_f1,
    electives_fac_f2,
    electives_sci_f3,
    electives_sci_f4,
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
    electives_dep_a1,
    electives_dep_a2,
    electives_dep_a3,
    electives_dep_a4,
    electives_dep_b1,
    electives_dep_b2,
    electives_dep_b3,
    electives_dep_b4,
    electives_fac_c1,
    electives_fac_c2,
    electives_fac_c3,
    electives_fac_c4,
    electives_fac_d1,
    electives_fac_d2,
    electives_fac_d3,
    electives_fac_d4,
    electives_fac_e1,
    electives_fac_e2,
    electives_fac_e3,
    electives_fac_e4,
    electives_fac_f1,
    electives_fac_f2,
    electives_sci_f3,
    electives_sci_f4,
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
