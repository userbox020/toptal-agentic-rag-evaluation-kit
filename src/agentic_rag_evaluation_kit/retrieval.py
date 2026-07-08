import re

from .models import Evidence


DEFAULT_DOCUMENTS = {
    "rag-design": "Reliable RAG systems need chunking, embeddings, retrieval evaluation, source grounding, and fallback behavior when evidence is weak.",
    "agent-design": "Production AI agents should expose explicit tool boundaries, deterministic routing rules, escalation paths, and audit-friendly traces.",
    "quality": "AI quality should be evaluated with groundedness, latency, cost, failure modes, prompt regression tests, and human review for high-risk outputs.",
    "integration": "LLM applications become useful when connected to APIs, databases, ticketing systems, internal tools, and workflow automation.",
}


def _tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


class Retriever:
    def __init__(self, documents: dict[str, str] | None = None) -> None:
        self.documents = documents or DEFAULT_DOCUMENTS

    def search(self, query: str, limit: int = 3) -> list[Evidence]:
        query_tokens = _tokens(query)
        ranked: list[Evidence] = []

        for source, text in self.documents.items():
            doc_tokens = _tokens(text)
            overlap = len(query_tokens & doc_tokens)
            union = len(query_tokens | doc_tokens) or 1
            score = overlap / union
            if score > 0:
                ranked.append(Evidence(source=source, text=text, score=round(score, 3)))

        return sorted(ranked, key=lambda item: item.score, reverse=True)[:limit]
