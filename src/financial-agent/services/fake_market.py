from __future__ import annotations

from copy import deepcopy


class FakeMarket:
    def __init__(self) -> None:
        self._assets = {
            "PETR4": {
                "ticker": "PETR4",
                "price": 37.42,
                "daily_change_pct": 0.84,
                "currency": "BRL",
                "source": "mock",
            },
            "VALE3": {
                "ticker": "VALE3",
                "price": 61.18,
                "daily_change_pct": -0.45,
                "currency": "BRL",
                "source": "mock",
            },
            "ITUB4": {
                "ticker": "ITUB4",
                "price": 35.77,
                "daily_change_pct": 0.31,
                "currency": "BRL",
                "source": "mock",
            },
        }

    def get_snapshot(self, tickers: list[str]) -> dict:
        selected = tickers or ["PETR4", "VALE3", "ITUB4"]

        assets = []
        for ticker in selected:
            asset = self._assets.get(
                ticker,
                {
                    "ticker": ticker,
                    "price": None,
                    "daily_change_pct": None,
                    "currency": "BRL",
                    "source": "mock_not_found",
                },
            )
            assets.append(deepcopy(asset))

        return {
            "assets": assets,
            "macro": {
                "selic_pct": 14.75,
                "ipca_12m_pct": 4.56,
                "usd_brl": 5.48,
                "source": "mock",
            },
            "warning": "Dados simulados para teste de fluxo.",
        }


fake_market = FakeMarket()
