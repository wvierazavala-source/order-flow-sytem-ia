from order_flow_system.bot import OrderFlowSystemBot, sample_context
from order_flow_system.data_layer import DataLayer
from order_flow_system.models import Asset, RiskMode


def test_generates_trade_for_valid_context():
    data = DataLayer(broker_feeds={}, macro_feeds={})
    macro = data.collect_macro_snapshot()
    bot = OrderFlowSystemBot(risk_mode=RiskMode.MEDIO)
    context = sample_context(Asset.BTCUSD, 63500.0, spread=1.8, volatility=2.3, macro=macro)

    result = bot.evaluate_and_trade(context)

    assert result.startswith("Orden enviada")


def test_blocks_by_spread_filter():
    data = DataLayer(broker_feeds={}, macro_feeds={})
    macro = data.collect_macro_snapshot()
    bot = OrderFlowSystemBot(risk_mode=RiskMode.CONSERVADOR)
    context = sample_context(Asset.EURUSD, 1.084, spread=9.0, volatility=0.7, macro=macro)

    result = bot.evaluate_and_trade(context)

    assert result == "Filtro bloqueó operación"
