"""Evidence-grounded Study Coach response contracts."""

from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class StudyCoachInsight(BaseModel):
    topic_name: str | None = None
    evidence: str
    observation: str
    next_step: str


class StudyCoachResponse(BaseModel):
    attempt_id: UUID
    provider: Literal["gemini", "deterministic"]
    notice: str | None = None
    insights: list[StudyCoachInsight]


class GeminiInsightCopy(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    observation: str
    next_step: str


class GeminiStudyCoachCopy(BaseModel):
    model_config = ConfigDict(extra="forbid")

    observations: list[GeminiInsightCopy]
