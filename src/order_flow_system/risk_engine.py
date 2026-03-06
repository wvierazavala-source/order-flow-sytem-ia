from __future__ import annotations

from dataclasses import dataclass

from .models import Asset, BotState, RiskMode, RISK_MODE_RULES, TradePlan


@dataclass
class RiskManagementEngine:
    max_daily_drawdown_pct: float = 2.5
    max_daily_loss_pct: float = 1.8

    def can_trade(self, state: BotState, asset: Asset, mode: RiskMode) -> bool:
        rules = RISK_MODE_RULES[mode]
        asset_trades = state.daily_trades.get(asset, 0)
        return (
            asset_trades < rules["max_trades_per_day"]
            and abs(state.daily_pnl) < self.max_daily_loss_pct
            and state.drawdown_pct < self.max_daily_drawdown_pct
        )

    def register_trade(self, state: BotState, asset: Asset) -> None:
        state.daily_trades[asset] = state.daily_trades.get(asset, 0) + 1

    def should_move_to_break_even(self, plan: TradePlan, current_price: float) -> bool:
        risk_size = abs(plan.entry - plan.stop_loss)
        if plan.side.value == "BUY":
            return current_price >= plan.entry + risk_size
        return current_price <= plan.entry - risk_size
