from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List


class Asset(str, Enum):
    XAUUSD = "XAUUSD"
    BTCUSD = "BTCUSD"
    SP500 = "SP500"
    US30 = "US30"
    NAS100 = "NAS100"
    EURUSD = "EURUSD"


class MarketBias(str, Enum):
    BULLISH = "Alcista"
    BEARISH = "Bajista"
    NEUTRAL = "Neutral"


class TradeSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


class RiskMode(str, Enum):
    CONSERVADOR = "Conservador"
    MEDIO = "Medio"
    AGRESIVO = "Agresivo"


RISK_MODE_RULES = {
    RiskMode.CONSERVADOR: {"max_trades_per_day": 1, "risk_per_trade": 0.0025},
    RiskMode.MEDIO: {"max_trades_per_day": 2, "risk_per_trade": 0.005},
    RiskMode.AGRESIVO: {"max_trades_per_day": 5, "risk_per_trade": 0.005},
}


@dataclass
class AssetModelConfig:
    asset: Asset
    volatility_factor: float
    default_rr: float
    footprint_threshold: float


@dataclass
class MacroSnapshot:
    interest_rate: float
    inflation: float
    gdp_growth: float
    dxy: float
    global_liquidity_index: float
    high_impact_news: bool
    geopolitical_risk_score: float


@dataclass
class InstitutionalSignals:
    in_order_block: bool
    in_fvg: bool
    bos: bool
    choch: bool
    liquidity_zone: bool
    equal_highs_lows: bool


@dataclass
class FootprintSignals:
    delta: float
    imbalance: float
    absorption: bool
    extreme_volume: bool
    exhaustion: bool


@dataclass
class MarketContext:
    asset: Asset
    price: float
    spread: float
    session_liquidity_score: float
    volatility: float
    macro: MacroSnapshot
    institutional: InstitutionalSignals
    footprint: FootprintSignals


@dataclass
class TradePlan:
    asset: Asset
    side: TradeSide
    entry: float
    stop_loss: float
    take_profit: float
    rr: float
    risk_pct: float
    rationale: List[str] = field(default_factory=list)


@dataclass
class BotState:
    daily_trades: Dict[Asset, int] = field(default_factory=dict)
    daily_pnl: float = 0.0
    drawdown_pct: float = 0.0
