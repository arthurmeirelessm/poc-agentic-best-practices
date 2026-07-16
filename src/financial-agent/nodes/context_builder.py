from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo

from langchain_core.messages import BaseMessage

from services.logger import log_node, log_state
from states.finance_state import FinanceState


def _message_to_text(message: BaseMessage) -> str:
    role = getattr(message, "type", message.__class__.__name__)
    content = str(getattr(message, "content", ""))
    return f"{role}: {content}"


def context_builder_node(state: FinanceState) -> dict:
    """
    Monta um pacote de contexto pequeno. Não envia o histórico inteiro
    automaticamente aos demais nós.
    """
    log_node("FINANCE CONTEXT BUILDER")

    history = state.get("conversation_history", [])
    recent_history = history[-6:]

    compact_history = [
        _message_to_text(message)
        for message in recent_history
        if str(getattr(message, "content", "")).strip()
    ]

    context = {
        "current_datetime": datetime.now(
            ZoneInfo("America/Sao_Paulo")
        ).isoformat(),
        "question": state["question"],
        "recent_history": compact_history,
        "user_profile": state.get("user_profile", {}),
        "locale": "pt-BR",
    }

    log_state("Contexto", context)

    return {
        "context": context,
        "conversation_summary": "\n".join(compact_history),
    }
