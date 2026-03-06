from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Dict

from .models import Asset, MacroSnapshot


@dataclass
class DataLayer:
    """Capa de datos orientada a arquitectura hedge fund."""

    broker_feeds: Dict[str, str]
    macro_feeds: Dict[str, str]

    def collect_market_prices(self) -> Dict[Asset, float]:
        return {
            Asset.XAUUSD: 2165.4,
            Asset.BTCUSD: 63420.0,
            Asset.SP500: 5320.5,
            Asset.US30: 39120.2,
            Asset.NAS100: 18650.1,
            Asset.EURUSD: 1.0842,
        }

    def collect_spreads(self) -> Dict[Asset, float]:
        return {
            Asset.XAUUSD: 0.28,
            Asset.BTCUSD: 15.0,
            Asset.SP500: 0.65,
            Asset.US30: 1.4,
            Asset.NAS100: 1.1,
            Asset.EURUSD: 0.00008,
        }

    def collect_macro_snapshot(self) -> MacroSnapshot:
        return MacroSnapshot(
            interest_rate=5.25,
            inflation=3.1,
            gdp_growth=2.2,
            dxy=103.4,
            global_liquidity_index=51.7,
            high_impact_news=False,
            geopolitical_risk_score=0.34,
        )

    def collect_volatility(self) -> Dict[Asset, float]:
        return {
            Asset.XAUUSD: 1.2,
            Asset.BTCUSD: 2.8,
            Asset.SP500: 0.9,
            Asset.US30: 1.0,
            Asset.NAS100: 1.4,
            Asset.EURUSD: 0.6,
        }

    def collect_timestamp(self) -> datetime:
        return datetime.utcnow()
