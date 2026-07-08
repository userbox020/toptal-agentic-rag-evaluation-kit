from .models import AIRequest, Evaluation, Evidence, ToolResult


class QualityEvaluator:
    def evaluate(
        self,
        request: AIRequest,
        answer: str,
        evidence: list[Evidence],
        tool_results: list[ToolResult],
    ) -> Evaluation:
        answer_terms = set(answer.lower().split())
        evidence_terms = set(" ".join(item.text for item in evidence).lower().split())
        groundedness = len(answer_terms & evidence_terms) / max(len(answer_terms), 1)

        latency = 0
        cost = 0.0
        for result in tool_results:
            latency = max(latency, int(result.output.get("estimated_latency_ms", 0)))
            cost = max(cost, float(result.output.get("monthly_cost_usd", 0.0)))

        risk_flags: list[str] = []
        if len(evidence) < 2:
            risk_flags.append("insufficient-evidence")
        if groundedness < 0.25:
            risk_flags.append("low-groundedness")
        if latency > request.latency_budget_ms:
            risk_flags.append("latency-budget-exceeded")
        if request.risk_tolerance == "low":
            risk_flags.append("low-risk-tolerance-review-required")

        return Evaluation(
            groundedness=round(groundedness, 3),
            evidence_count=len(evidence),
            estimated_latency_ms=latency,
            estimated_cost_usd=cost,
            requires_human_review=bool(risk_flags),
            risk_flags=risk_flags,
        )
