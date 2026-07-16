from __future__ import annotations

from services.bedrock_service import bedrock_service
from services.logger import log_node, log_state
from states.finance_state import FinanceState


def investment_node(state: FinanceState) -> dict:
    """
    Usa Bedrock somente depois de RAG e dados de mercado estarem disponíveis.
    """
    log_node("INVESTMENT ANALYZER")

    results = state.get("results", {})

    prompt = bedrock_service.load_prompt("investment_analysis.txt").format(
        question=state["question"],
        user_profile=bedrock_service.to_json(
            state.get("user_profile", {})
        ),
        documents=bedrock_service.to_json(
            results.get("rag_documents", [])
        ),
        market_data=bedrock_service.to_json(
            results.get("market_data", {})
        ),
    )

    analysis = bedrock_service.invoke_text(
        prompt=prompt,
        max_tokens=900,
    )

    updated_results = dict(results)
    updated_results["investment_analysis"] = analysis

    log_state("Análise", {"investment_analysis": analysis})

    return {"results": updated_results}
