from __future__ import annotations

import re

from services.fake_market import fake_market
from services.logger import log_node, log_state
from states.finance_state import FinanceState


TICKER_PATTERN = re.compile(r"\b[A-Z]{4}\d{1,2}\b")


def _extract_tickers(question: str) -> list[str]:
    return list(dict.fromkeys(TICKER_PATTERN.findall(question.upper())))


def market_api_node(state: FinanceState) -> dict:
    """
    Mock de API externa. Não usa LLM para buscar dados determinísticos.
    """
    log_node("MARKET API MOCK")

    tickers = _extract_tickers(state["question"])
    market_data = fake_market.get_snapshot(tickers=tickers)

    results = dict(state.get("results", {}))
    results["market_data"] = market_data

    log_state("Dados de mercado", market_data)

    return {"results": results}
