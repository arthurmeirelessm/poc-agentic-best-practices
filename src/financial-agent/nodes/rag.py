from __future__ import annotations

from services.fake_rag import fake_rag
from services.logger import log_node, log_state
from states.finance_state import FinanceState


def rag_node(state: FinanceState) -> dict:
    """
    Mock de recuperação. Depois, substitua FakeRAG por Bedrock Knowledge Bases.
    Este nó não usa LLM.
    """
    log_node("RAG MOCK")

    documents = fake_rag.search(
        query=state["question"],
        limit=3,
    )

    results = dict(state.get("results", {}))
    results["rag_documents"] = documents

    log_state("Documentos recuperados", documents)

    return {"results": results}
