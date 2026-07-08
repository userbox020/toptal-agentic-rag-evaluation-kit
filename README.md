# Toptal Agentic RAG Evaluation Kit

Compact reference implementation for production-oriented AI engineering: retrieval, tool routing, deterministic synthesis, and output evaluation before an answer is returned.

This project is intentionally small enough to review quickly, but it demonstrates the practical boundaries needed for an AI Engineer building reliable LLM-powered applications and agentic workflows.

## Why This Exists

Toptal's AI Engineer role emphasizes production AI applications, agents, RAG pipelines, orchestration frameworks, tool/API integrations, quality evaluation, latency, cost, and reliability. This repo demonstrates those concerns without requiring paid model keys.

## What It Shows

- RAG-style retrieval over operational AI engineering notes.
- Agent-style workflow routing between retrieval, tool calls, and synthesis.
- Tool/API integration boundary using a deterministic budget estimator.
- Evaluation of grounding, evidence coverage, latency budget, and estimated cost.
- FastAPI endpoint for product integration.
- Offline tests that validate behavior without network calls.

## Architecture

```text
AIRequest
  -> Retriever
  -> WorkflowRouter
  -> optional tool calls
  -> deterministic synthesis
  -> QualityEvaluator
  -> AIResponse
```

The default implementation is deterministic so reviewers can run it immediately. The same interfaces can be replaced with OpenAI, local LLMs, LangChain/LangGraph/LlamaIndex, pgvector, ChromaDB, Pinecone, LangSmith, LangFuse, OpenTelemetry, or a human review queue.

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m uvicorn agentic_rag_evaluation_kit.api:app --reload
```

Example request:

```json
{
  "question": "How should we launch a support AI agent with retrieval, cost controls, and human review?",
  "risk_tolerance": "medium",
  "latency_budget_ms": 900,
  "expected_monthly_requests": 50000
}
```

## Production Extensions

- Replace lexical retrieval with embeddings and a vector database.
- Replace deterministic synthesis with an LLM chain or LangGraph node.
- Add API tools for CRM, ticketing, databases, or internal systems.
- Emit evaluation metrics to OpenTelemetry, Prometheus, LangSmith, or LangFuse.
- Add persisted review queues for low-confidence or high-risk responses.

## Fit For Toptal

This project communicates how I approach production AI work: practical delivery, explicit tradeoffs, measurable output quality, and reliable integration boundaries instead of fragile demos.
