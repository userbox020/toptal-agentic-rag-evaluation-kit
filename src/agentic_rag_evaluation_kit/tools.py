from .models import AIRequest, ToolResult


class CostLatencyEstimator:
    name = "cost-latency-estimator"

    def run(self, request: AIRequest, evidence_count: int) -> ToolResult:
        retrieval_ms = 120 + (evidence_count * 40)
        model_ms = 450 if request.risk_tolerance != "low" else 650
        estimated_latency = retrieval_ms + model_ms
        estimated_cost = request.expected_monthly_requests * 0.0008

        return ToolResult(
            name=self.name,
            output={
                "estimated_latency_ms": estimated_latency,
                "monthly_cost_usd": round(estimated_cost, 2),
                "retrieval_steps": evidence_count,
            },
        )
