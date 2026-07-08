from agentic_rag_evaluation_kit import AIRequest, AgenticRagWorkflow, Retriever


def test_agentic_rag_workflow_returns_grounded_answer() -> None:
    response = AgenticRagWorkflow().run(
        AIRequest(
            question="How should we build a RAG AI agent with tools and quality evaluation?",
            risk_tolerance="medium",
            latency_budget_ms=1000,
            expected_monthly_requests=50000,
        )
    )

    assert len(response.evidence) >= 2
    assert response.tool_results[0].name == "cost-latency-estimator"
    assert "retrieval-grounded" in response.answer
    assert response.evaluation.groundedness >= 0.25
    assert response.evaluation.estimated_cost_usd == 40.0


def test_low_risk_tolerance_adds_human_review_flag() -> None:
    response = AgenticRagWorkflow().run(
        AIRequest(
            question="Launch a support AI agent connected to internal tools and customer data",
            risk_tolerance="low",
        )
    )

    assert response.evaluation.requires_human_review is True
    assert "low-risk-tolerance-review-required" in response.evaluation.risk_flags


def test_weak_retrieval_flags_insufficient_evidence() -> None:
    workflow = AgenticRagWorkflow(retriever=Retriever({"styling": "colors typography layout"}))
    response = workflow.run(
        AIRequest(question="How should we evaluate an LLM retrieval workflow for production?")
    )

    assert response.evaluation.requires_human_review is True
    assert "insufficient-evidence" in response.evaluation.risk_flags
