from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Optional

from .market_analysis import MarketAnalysisEngine
from .models import (
    Asset,
    AssetModelConfig,
    MarketBias,
    MarketContext,
    RiskMode,
    RISK_MODE_RULES,
    TradePlan,
    TradeSide,
)


@dataclass
class StrategyEngine:
    analysis_engine: MarketAnalysisEngine
    asset_models: Dict[Asset, AssetModelConfig] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.asset_models:
            return
        self.asset_models = {
            Asset.XAUUSD: AssetModelConfig(Asset.XAUUSD, volatility_factor=1.3, default_rr=8.0, footprint_threshold=180),
            Asset.BTCUSD: AssetModelConfig(Asset.BTCUSD, volatility_factor=2.4, default_rr=15.0, footprint_threshold=550),
            Asset.SP500: AssetModelConfig(Asset.SP500, volatility_factor=0.9, default_rr=7.0, footprint_threshold=120),
            Asset.US30: AssetModelConfig(Asset.US30, volatility_factor=1.1, default_rr=6.0, footprint_threshold=150),
            Asset.NAS100: AssetModelConfig(Asset.NAS100, volatility_factor=1.4, default_rr=9.0, footprint_threshold=170),
            Asset.EURUSD: AssetModelConfig(Asset.EURUSD, volatility_factor=0.7, default_rr=5.0, footprint_threshold=90),
        }

    def build_trade_plan(self, context: MarketContext, risk_mode: RiskMode) -> Optional[TradePlan]:
        model = self.asset_models[context.asset]
        macro_bias = self.analysis_engine.compute_macro_bias(context.macro)

        if macro_bias == MarketBias.NEUTRAL:
            return None

        if not self.analysis_engine.validate_smc_zone(context.institutional):
            return None

        if not self.analysis_engine.confirm_footprint(context.footprint, threshold=model.footprint_threshold):
            return None

        side = TradeSide.BUY if macro_bias == MarketBias.BULLISH else TradeSide.SELL
        stop_distance = context.volatility * model.volatility_factor
        rr = max(5.0, min(30.0, model.default_rr + (context.volatility * 2)))

        if side == TradeSide.BUY:
            stop_loss = context.price - stop_distance
            take_profit = context.price + (stop_distance * rr)
        else:
            stop_loss = context.price + stop_distance
            take_profit = context.price - (stop_distance * rr)

        rules = RISK_MODE_RULES[risk_mode]
        return TradePlan(
            asset=context.asset,
            side=side,
            entry=context.price,
            stop_loss=round(stop_loss, 5),
            take_profit=round(take_profit, 5),
            rr=round(rr, 2),
            risk_pct=rules["risk_per_trade"],
            rationale=[
                f"Sesgo macro: {macro_bias.value}",
                "Validación SMC en zona institucional",
                "Confirmación footprint por delta/imbalance/absorción",
            ],
        )
