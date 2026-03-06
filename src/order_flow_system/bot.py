from __future__ import annotations

from dataclasses import dataclass

from .execution_engine import ExecutionEngine, PaperBrokerAdapter
from .market_analysis import MarketAnalysisEngine
from .models import (
    Asset,
    BotState,
    FootprintSignals,
    InstitutionalSignals,
    MarketContext,
    RiskMode,
)
from .risk_engine import RiskManagementEngine
from .strategy_engine import StrategyEngine


@dataclass
class OrderFlowSystemBot:
    risk_mode: RiskMode
    max_spread_filter: float = 3.0
    min_liquidity_score: float = 0.45

    def __post_init__(self) -> None:
        self.state = BotState()
        self.analysis = MarketAnalysisEngine()
        self.strategy = StrategyEngine(self.analysis)
        self.risk = RiskManagementEngine()
        self.execution = ExecutionEngine(PaperBrokerAdapter())

    def _passes_filters(self, context: MarketContext) -> bool:
        if context.macro.high_impact_news:
            return False
        if context.session_liquidity_score < self.min_liquidity_score:
            return False
        if context.spread > self.max_spread_filter:
            return False
        if context.volatility < 0.2:
            return False
        return True

    def evaluate_and_trade(self, context: MarketContext) -> str:
        if not self._passes_filters(context):
            return "Filtro bloqueó operación"

        if not self.risk.can_trade(self.state, context.asset, self.risk_mode):
            return "Riesgo bloqueó operación"

        trade_plan = self.strategy.build_trade_plan(context, self.risk_mode)
        if trade_plan is None:
            return "Sin setup válido"

        order_id = self.execution.execute_trade(trade_plan)
        self.risk.register_trade(self.state, context.asset)
        return f"Orden enviada: {order_id}"


def sample_context(asset: Asset, price: float, spread: float, volatility: float, macro) -> MarketContext:
    return MarketContext(
        asset=asset,
        price=price,
        spread=spread,
        session_liquidity_score=0.8,
        volatility=volatility,
        macro=macro,
        institutional=InstitutionalSignals(
            in_order_block=True,
            in_fvg=True,
            bos=True,
            choch=False,
            liquidity_zone=True,
            equal_highs_lows=True,
        ),
        footprint=FootprintSignals(
            delta=650,
            imbalance=1.8,
            absorption=True,
            extreme_volume=True,
            exhaustion=False,
        ),
    )
