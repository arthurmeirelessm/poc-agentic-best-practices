from __future__ import annotations

from services.bedrock_service import bedrock_service
from services.logger import log_node, log_state
from states.finance_state import FinanceState


def aggregator_node(state: FinanceState) -> dict:
    """
    Agregação determinística: prepara apenas os dados existentes.
    Não chama Bedrock.
    """
    log_node("AGGREGATOR")

    results = state.get("results", {})

    payload = {
        "question": state["question"],
        "intent": state.get("intent", ""),
        "user_profile": state.get("user_profile", {}),
        "rag_documents": results.get("rag_documents", []),
        "market_data": results.get("market_data", {}),
        "investment_analysis": results.get("investment_analysis", ""),
    }

    aggregated_context = bedrock_service.to_json(payload)

    log_state("Contexto agregado", payload)

    return {"aggregated_context": aggregated_context}
