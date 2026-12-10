---
tags:
  - Methodology
  - Data quality
---

# Data Quality

The data published by grid operators arrives with delays, gaps and occasional errors. Wattnet cleans it before calculating any metric.

## Outlier Detection

Each new value is compared with the recent history of its series. Wattnet looks for:

- Sudden drops to zero in a source that normally produces a significant amount.
- Values that are statistically very unlikely given that history.
- Jumps of an order of magnitude, typical of reporting errors such as a wrong unit.

When later data confirms that a change was real, the value is kept. Otherwise it is replaced by an estimate.

## Estimation of Missing Data

Missing values are estimated from the history of the same series:

1. If there are known values before and after the gap, Wattnet interpolates between them.
2. If there are only earlier values, it uses an autoregressive model that accounts for the daily pattern.
3. If neither is possible, it falls back to the typical value at that time of day or to the recent trend.

Estimates are checked against what is usual at that time of day, so that, for instance, no solar generation is estimated in the middle of the night.

## How Estimated Data Is Flagged

The API reports whether the data behind each value is complete, estimated or missing, and whether the value is final. See [Data quality flags](../user-guide/api/api-data-model.md#data-quality-flags).
