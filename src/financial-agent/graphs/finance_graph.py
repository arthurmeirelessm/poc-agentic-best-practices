from __future__ import annotations

from langgraph.graph import END, START, StateGraph

from nodes.aggregator import aggregator_node
from nodes.context_builder import context_builder_node
from nodes.investment import investment_node
from nodes.market_api import market_api_node
from nodes.planner import planner_node
from nodes.rag import rag_node
from nodes.response import finance_response_node
from states.finance_state import FinanceState


def route_finance_execution(state: FinanceState) -> str:
    """
    Seleciona somente o caminho necessário:

    knowledge:
        RAG -> agregador -> resposta

    market:
        API de mercado -> agregador -> resposta

    investment:
        RAG -> API de mercado -> análise -> agregador -> resposta

    direct:
        agregador -> resposta
    """
    path = state.get("execution_path", "direct")

    if path not in {"knowledge", "market", "investment", "direct"}:
        return "direct"

    return path


def route_after_rag(state: FinanceState) -> str:
    if state.get("execution_path") == "investment":
        return "market_api"

    return "aggregator"


def route_after_market(state: FinanceState) -> str:
    if state.get("execution_path") == "investment":
        return "investment"

    return "aggregator"


def build_finance_graph():
    builder = StateGraph(FinanceState)

    builder.add_node("context_builder", context_builder_node)
    builder.add_node("planner", planner_node)
    builder.add_node("rag", rag_node)
    builder.add_node("market_api", market_api_node)
    builder.add_node("investment", investment_node)
    builder.add_node("aggregator", aggregator_node)
    builder.add_node("response", finance_response_node)

    builder.add_edge(START, "context_builder")
    builder.add_edge("context_builder", "planner")

    builder.add_conditional_edges(
        "planner",
        route_finance_execution,
        {
            "knowledge": "rag",
            "market": "market_api",
            "investment": "rag",
            "direct": "aggregator",
        },
    )

    builder.add_conditional_edges(
        "rag",
        route_after_rag,
        {
            "market_api": "market_api",
            "aggregator": "aggregator",
        },
    )

    builder.add_conditional_edges(
        "market_api",
        route_after_market,
        {
            "investment": "investment",
            "aggregator": "aggregator",
        },
    )

    builder.add_edge("investment", "aggregator")
    builder.add_edge("aggregator", "response")
    builder.add_edge("response", END)

    return builder.compile()


finance_graph = build_finance_graph()
