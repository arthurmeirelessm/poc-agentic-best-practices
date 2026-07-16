from __future__ import annotations
from zipfile import Path
from pathlib import Path

from langchain_core.messages import AIMessage
from langgraph import graph
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command
from langchain_core.runnables.graph import MermaidDrawMethod
from graphs.finance_graph import finance_graph
from nodes.domain_router import domain_router_node
from nodes.entry_guard import entry_guard_node
from nodes.response import general_response_node
from states.finance_state import FinanceState
from states.main_state import MainState


def route_after_guard(state: MainState) -> str:
    return "blocked_response" if state.get("blocked", False) else "domain_router"


def blocked_response_node(state: MainState) -> dict:
    response = state.get("error") or "A mensagem não pôde ser processada."
    return {
        "response": response,
        "messages": [AIMessage(content=response)],
    }


def finance_graph_node(state: MainState) -> dict:
    """Adapter entre o estado genérico e o estado especializado de finanças."""
    
    png = finance_graph.get_graph().draw_mermaid_png(
    draw_method=MermaidDrawMethod.PYPPETEER
)

    output_path = Path(__file__).parent / "workflow_FINANCE.png"
    output_path.write_bytes(png)

    print(f"Workflow salvo em: {output_path}")
    finance_input: FinanceState = {
        "question": state["user_input"],
        "user_id": state["user_id"],
        "conversation_history": state.get("messages", [])[-8:],
        "conversation_summary": "",
        "user_profile": {
            "risk_profile": "moderado",
            "base_currency": "BRL",
        },
        "context": {},
        "intent": "",
        "execution_path": "",
        "results": {},
        "aggregated_context": "",
        "answer": "",
        "error": "",
    }

    finance_result = finance_graph.invoke(finance_input)
    response = finance_result.get(
        "answer",
        "Não foi possível processar a solicitação financeira.",
    )

    return {
        "domain": "finance",
        "response": response,
        "messages": [AIMessage(content=response)],
    }


def build_main_graph():
    builder = StateGraph(MainState)

    builder.add_node("entry_guard", entry_guard_node)
    builder.add_node("domain_router", domain_router_node)
    builder.add_node("general_response", general_response_node)
    builder.add_node("finance_graph", finance_graph_node)
    builder.add_node("blocked_response", blocked_response_node)

    builder.add_edge(START, "entry_guard")

    builder.add_conditional_edges(
        "entry_guard",
        route_after_guard,
        {
            "blocked_response": "blocked_response",
            "domain_router": "domain_router",
        },
    )

    # domain_router_node usa Command(goto=...).
    builder.add_edge("general_response", END)
    builder.add_edge("finance_graph", END)
    builder.add_edge("blocked_response", END)

    return builder.compile()
