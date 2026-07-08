from typing import Literal

from pydantic import BaseModel, Field


RiskTolerance = Literal["low", "medium", "high"]


class AIRequest(BaseModel):
    question: str = Field(min_length=10)
    risk_tolerance: RiskTolerance = "medium"
    latency_budget_ms: int = Field(default=1000, ge=100, le=10000)
    expected_monthly_requests: int = Field(default=10000, ge=1)


class Evidence(BaseModel):
    source: str
    text: str
    score: float


class ToolResult(BaseModel):
    name: str
    output: dict[str, float | int | str]


class Evaluation(BaseModel):
    groundedness: float
    evidence_count: int
    estimated_latency_ms: int
    estimated_cost_usd: float
    requires_human_review: bool
    risk_flags: list[str]


class AIResponse(BaseModel):
    answer: str
    evidence: list[Evidence]
    tool_results: list[ToolResult]
    evaluation: Evaluation
