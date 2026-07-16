from __future__ import annotations

from typing import Literal

from langgraph.types import Command
from pydantic import BaseModel, Field

from services.bedrock_service import bedrock_service
from services.logger import log_node, log_state
from states.main_state import MainState


class DomainDecision(BaseModel):
    domain: Literal["general", "finance"] = Field(
        description="Domínio responsável por responder à mensagem."
    )
    reason: str = Field(description="Motivo curto da classificação.")


CASUAL_MESSAGES = {
    "oi",
    "olá",
    "ola",
    "bom dia",
    "boa tarde",
    "boa noite",
    "obrigado",
    "obrigada",
    "valeu",
    "tchau",
}


def domain_router_node(
    state: MainState,
) -> Command[Literal["general_response", "finance_graph"]]:
    log_node("DOMAIN ROUTER")

    text = state["user_input"].strip()
    normalized = text.casefold().rstrip("!?. ")

    # Short-circuit determinístico: evita Bedrock para mensagens triviais.
    if normalized in CASUAL_MESSAGES:
        decision = {"domain": "general", "reason": "Mensagem casual conhecida."}
        log_state("Decisão", decision)
        return Command(
            goto="general_response",
            update={"domain": "general"},
        )

    prompt = bedrock_service.load_prompt("domain_router.txt").format(
        user_input=text
    )

    decision = bedrock_service.invoke_structured(
        prompt=prompt,
        schema=DomainDecision,
        max_tokens=250,
    )

    log_state("Decisão", decision.model_dump())

    destination = (
        "finance_graph"
        if decision.domain == "finance"
        else "general_response"
    )

    return Command(
        goto=destination,
        update={"domain": decision.domain},
    )
