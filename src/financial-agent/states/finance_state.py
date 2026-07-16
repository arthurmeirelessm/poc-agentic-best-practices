from __future__ import annotations

from typing import TypedDict

from langchain_core.messages import AnyMessage


class FinanceState(TypedDict, total=False):
    # Entrada do subgrafo.
    question: str
    user_id: str
    conversation_history: list[AnyMessage]

    # Contexto específico do domínio.
    conversation_summary: str
    user_profile: dict
    context: dict

    # Decisão do planner.
    intent: str
    execution_path: str

    # Resultados das capacidades.
    results: dict
    aggregated_context: str

    # Saída.
    answer: str
    error: str
