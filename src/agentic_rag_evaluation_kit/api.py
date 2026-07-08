from fastapi import FastAPI

from .models import AIRequest, AIResponse
from .workflow import AgenticRagWorkflow

app = FastAPI(title="Toptal Agentic RAG Evaluation Kit")
workflow = AgenticRagWorkflow()


@app.post("/run", response_model=AIResponse)
def run_workflow(request: AIRequest) -> AIResponse:
    return workflow.run(request)
