from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from .models import TradePlan


class BrokerAdapter(Protocol):
    def send_order(self, plan: TradePlan) -> str: ...

    def modify_stop_loss(self, order_id: str, new_stop_loss: float) -> None: ...

    def close_order(self, order_id: str) -> None: ...


@dataclass
class ExecutionEngine:
    broker_adapter: BrokerAdapter

    def execute_trade(self, plan: TradePlan) -> str:
        return self.broker_adapter.send_order(plan)

    def move_stop_to_break_even(self, order_id: str, plan: TradePlan) -> None:
        self.broker_adapter.modify_stop_loss(order_id, plan.entry)


@dataclass
class PaperBrokerAdapter:
    """Adaptador de referencia para MT4/MT5/cTrader vía APIs reales o bridges."""

    def send_order(self, plan: TradePlan) -> str:
        return f"PAPER-{plan.asset.value}-{plan.side.value}"

    def modify_stop_loss(self, order_id: str, new_stop_loss: float) -> None:
        _ = (order_id, new_stop_loss)

    def close_order(self, order_id: str) -> None:
        _ = order_id
