from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass
class MonitoringSystem:
    def build_kpis(self, balance: float, equity: float, wins: int, losses: int, gross_profit: float, gross_loss: float) -> Dict[str, float]:
        drawdown = max(0.0, (balance - equity) / balance * 100) if balance else 0.0
        winrate = (wins / (wins + losses) * 100) if (wins + losses) else 0.0
        profit_factor = (gross_profit / abs(gross_loss)) if gross_loss else 0.0
        return {
            "drawdown_pct": round(drawdown, 2),
            "winrate_pct": round(winrate, 2),
            "profit_factor": round(profit_factor, 2),
        }
