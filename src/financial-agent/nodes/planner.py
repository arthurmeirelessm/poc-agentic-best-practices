from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

from services.bedrock_service import bedrock_service
from services.logger import log_node, log_state
from states.finance_state import FinanceState


class FinancePlan(BaseModel):
    intent: Literal[
        "financial_education",
        "market_data",
        "investment_analysis",
        "general_finance",
    ]
    execution_path: Literal["knowledge", "market", "investment", "direct"]
    reason: str = Field(description="Explicação curta da escolha do caminho.")


def planner_node(state: FinanceState) -> dict:
    """
    Uma única chamada estruturada ao Bedrock decide quanto do grafo executar.
    """
    log_node("FINANCE PLANNER")

    prompt = bedrock_service.load_prompt("finance_planner.txt").format(
        question=state["question"],
        context=bedrock_service.to_json(state.get("context", {})),
    )

    plan = bedrock_service.invoke_structured(
        prompt=prompt,
        schema=FinancePlan,
        max_tokens=350,
    )

    result = {
        "intent": plan.intent,
        "execution_path": plan.execution_path,
    }

    log_state(
        "Plano",
        {
            **result,
            "reason": plan.reason,
        },
    )

    return result
