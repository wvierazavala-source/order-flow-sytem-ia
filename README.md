# Order Flow System Bot

Sistema de trading automatizado avanzado con enfoque institucional, construido para operar:

- XAUUSD
- BTCUSD
- SP500
- US30
- NAS100
- EURUSD

## Enfoque de decisión (3 módulos)

1. **Análisis Macroeconómico**
   - Tasas de interés, inflación, PIB, DXY, liquidez global, calendario y geopolítica.
   - Clasifica sesgo en: Alcista / Bajista / Neutral.
   - El sistema solo ejecuta en dirección del sesgo macro.

2. **Estructura Institucional (Smart Money Concepts)**
   - Detección de Order Blocks, Fair Value Gaps, BOS, CHoCH, zonas de liquidez, equal highs/lows.
   - Solo habilita setups en zonas institucionales relevantes.

3. **Confirmación Footprint (Order Flow)**
   - Delta, imbalances, absorción, volumen extremo y agotamiento.
   - Solo ejecuta si hay confirmación de flujo de órdenes.

## Gestión de riesgo

- **Conservador**: 1 trade/día, 0.25% riesgo
- **Medio**: 2 trades/día, 0.50% riesgo
- **Agresivo**: 5 trades/día, 0.50% riesgo

Reglas automáticas:

- Move SL to Break Even al alcanzar R:R 1:1
- TP dinámico entre 1:5 y 1:30 basado en volatilidad + estructura + liquidez
- Filtros: noticias de alto impacto, baja liquidez, spread alto, consolidación extrema

## Arquitectura técnica estilo hedge fund

- **Data Layer**: ingestión de precios, volumen, order flow, macro, calendario y volatilidad
- **Market Analysis Engine**: macro + SMC + footprint
- **Strategy Engine**: validación de setup, sizing, SL/TP, R:R
- **Risk Management Engine**: límites de trades, riesgo por operación, drawdown y pérdida diaria
- **Execution Engine**: envío de órdenes, modificación de SL, BE, cierre automático
- **Monitoring System**: KPIs (drawdown, winrate, profit factor)

## Integraciones de broker

La arquitectura está preparada para conectar adaptadores API para:

- MetaTrader 4
- MetaTrader 5
- cTrader
- otros brokers/plataformas compatibles

## Dashboard institucional (estilo Bloomberg)

En `dashboard/index.html` se incluye un panel con:

- Balance y PnL diario/semanal/mensual
- Drawdown actual
- Bots activos y riesgo en uso
- Tabla de trades
- Estadísticas (equity, winrate, profit factor)
- Panel de control (activar/desactivar bot, modo de riesgo, broker)

## Ejecución rápida

```bash
pytest -q
python -m http.server 8000
```

Luego abrir `http://localhost:8000/dashboard/`.
