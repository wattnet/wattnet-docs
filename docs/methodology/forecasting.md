---
tags:
  - Methodology
  - Forecasting
---

# Forecasting

Wattnet forecasts the carbon and water footprint of each zone up to **72 hours ahead**, in 15-minute steps (288 values). Knowing when electricity will be cleaner makes it possible to schedule flexible consumption, such as computing jobs or vehicle charging, for those hours.

Forecasts cover both footprints, both scopes (operational and life-cycle) and both the electricity generated in a zone and the electricity consumed in it. The whole 72-hour forecast is recalculated as new data arrives.

## The Model

Each series has its own **autoregressive model with exogenous variables** (ARX): it predicts the next value from the previous ones, helped by information that is known in advance, in this case the time.

| Component | What it captures |
| --- | --- |
| The previous 24 hours (96 values) | The recent level and shape of the series. |
| The values at the same time 2, 3 and 4 days before | Patterns that repeat from one day to the next. |
| Sine and cosine functions of the time of day and day of the week | Daily and weekly cycles, such as solar production at noon or lower demand at weekends. |
| A constant term | The base level of the series. |

The model is fitted on the logarithm of the series and needs at least 8 days of history. The forecasted [water impact](water-impact.md) and [environmental score](environmental-score.md) are derived from the forecasted footprints.

## Accuracy

The model was evaluated on data from 2024, forecasting 72 hours ahead and repeating the test with five different amounts of training data. The errors averaged over all zones were:

| Footprint | Mean absolute error (MAE) | Root mean square error (RMSE) |
| --- | --- | --- |
| Carbon (gCO₂eq/kWh) | 31.6 ± 24.6 | 39.2 ± 30.1 |
| Water (L/kWh) | 1.40 ± 1.50 | 1.70 ± 1.76 |

The large deviations reflect that accuracy depends a lot on the zone. For the operational carbon footprint of the consumed electricity, for example:

| Zone | Mean absolute error (gCO₂eq/kWh) | Range of the footprint in the zone |
| --- | --- | --- |
| France | 3.3 | 8 to 67 |
| Finland | 19.2 | 55 to 243 |
| Spain | 25.4 | 33 to 241 |
| Poland | 51.0 | 226 to 682 |

## Limitations

The model only learns from the past of each series. It does not use weather or solar and wind production forecasts, so it cannot anticipate a sudden change that has no precedent in the recent days.

## Forecasts in Place of Missing Data

Forecasts are also shown for recent intervals whose real data has not arrived yet, and are replaced once it does. See [Data quality flags](../user-guide/api/api-data-model.md#data-quality-flags).

## Reference

M. Castrillo, J. Iglesias Blanco, J. Sáinz-Pardo Díaz and Á. López García, "Wattnet: Matching electricity consumption with low-carbon, low-water footprint energy supply", *Sustainable Computing: Informatics and Systems*, vol. 52, 101473, 2026. [doi:10.1016/j.suscom.2026.101473](https://doi.org/10.1016/j.suscom.2026.101473)
