from .evaluator import QualityEvaluator
from .models import AIRequest, AIResponse, Evidence
from .retrieval import Retriever
from .tools import CostLatencyEstimator


class AgenticRagWorkflow:
    def __init__(
        self,
        retriever: Retriever | None = None,
        evaluator: QualityEvaluator | None = None,
    ) -> None:
        self.retriever = retriever or Retriever()
        self.evaluator = evaluator or QualityEvaluator()
        self.estimator = CostLatencyEstimator()

    def run(self, request: AIRequest) -> AIResponse:
        evidence = self.retriever.search(request.question)
        tool_results = [self.estimator.run(request, len(evidence))]
        answer = self._synthesize(request, evidence)
        evaluation = self.evaluator.evaluate(request, answer, evidence, tool_results)

        return AIResponse(
            answer=answer,
            evidence=evidence,
            tool_results=tool_results,
            evaluation=evaluation,
        )

    def _synthesize(self, request: AIRequest, evidence: list[Evidence]) -> str:
        if not evidence:
            return "The available knowledge base does not provide enough evidence. Route this request to human review."

        sources = ", ".join(item.source for item in evidence)
        return (
            "Build the AI workflow with retrieval-grounded context, explicit tool/API boundaries, "
            "quality evaluation, latency and cost checks, and a human review gate for risky outputs. "
            f"Use evidence from {sources}. Risk tolerance is {request.risk_tolerance}."
        )
