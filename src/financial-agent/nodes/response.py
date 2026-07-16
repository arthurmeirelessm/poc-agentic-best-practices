from __future__ import annotations

from langchain_core.messages import AIMessage

from services.bedrock_service import bedrock_service
from services.logger import log_node, log_state
from states.finance_state import FinanceState
from states.main_state import MainState


def general_response_node(state: MainState) -> dict:
    """
    Para saudações conhecidas, responde sem Bedrock.
    Para mensagens gerais não triviais, usa Bedrock.
    """
    log_node("GENERAL RESPONSE")

    normalized = state["user_input"].casefold().strip().rstrip("!?. ")

    if normalized in {
        "oi",
        "olá",
        "ola",
        "bom dia",
        "boa tarde",
        "boa noite",
    }:
        answer = "Olá! Posso ajudar com dúvidas financeiras e de investimentos."
    elif normalized in {"obrigado", "obrigada", "valeu"}:
        answer = "Por nada!"
    elif normalized == "tchau":
        answer = "Até mais!"
    else:
        prompt = bedrock_service.load_prompt("general_response.txt").format(
            user_input=state["user_input"]
        )
        answer = bedrock_service.invoke_text(
            prompt=prompt,
            max_tokens=500,
        )

    log_state("Resposta", {"answer": answer})

    return {
        "response": answer,
        "messages": [AIMessage(content=answer)],
    }


def finance_response_node(state: FinanceState) -> dict:
    """
    Único nó responsável por redigir a resposta financeira final.
    """
    log_node("FINANCE RESPONSE")

    prompt = bedrock_service.load_prompt("finance_response.txt").format(
        question=state["question"],
        aggregated_context=state.get("aggregated_context", "{}"),
    )

    answer = bedrock_service.invoke_text(
        prompt=prompt,
        max_tokens=1_200,
    )

    log_state("Resposta", {"answer": answer})

    return {"answer": answer}
