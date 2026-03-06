from __future__ import annotations

from dataclasses import dataclass

from .models import FootprintSignals, InstitutionalSignals, MacroSnapshot, MarketBias


@dataclass
class MarketAnalysisEngine:
    def compute_macro_bias(self, macro: MacroSnapshot) -> MarketBias:
        bullish_score = 0
        bearish_score = 0

        bullish_score += 1 if macro.inflation < 3.5 else 0
        bullish_score += 1 if macro.gdp_growth > 2.0 else 0
        bullish_score += 1 if macro.global_liquidity_index > 50 else 0
        bearish_score += 1 if macro.interest_rate > 5.5 else 0
        bearish_score += 1 if macro.dxy > 104 else 0
        bearish_score += 1 if macro.geopolitical_risk_score > 0.6 else 0

        if macro.high_impact_news:
            return MarketBias.NEUTRAL

        if bullish_score - bearish_score >= 2:
            return MarketBias.BULLISH
        if bearish_score - bullish_score >= 2:
            return MarketBias.BEARISH
        return MarketBias.NEUTRAL

    def validate_smc_zone(self, signals: InstitutionalSignals) -> bool:
        structure = signals.bos or signals.choch
        zone = signals.in_order_block or signals.in_fvg or signals.liquidity_zone
        return structure and zone

    def confirm_footprint(self, footprint: FootprintSignals, threshold: float) -> bool:
        directional_pressure = abs(footprint.delta) > threshold and footprint.imbalance > 1.4
        micro_confirmation = footprint.absorption or footprint.extreme_volume or footprint.exhaustion
        return directional_pressure and micro_confirmation
