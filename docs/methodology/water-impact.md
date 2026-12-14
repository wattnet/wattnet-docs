---
tags:
  - Methodology
  - Water impact
---

# Water Impact

A litre of water consumed where water is plentiful does not do the same harm as a litre consumed in the middle of a drought. The **water footprint** counts the litres; the **water impact** weights them by how scarce water is in the place and month they are consumed.

## AWARE 2.0

Wattnet measures water scarcity with [AWARE](https://wulca-waterlca.org/aware/) (Available WAter REmaining), the method developed by the WULCA working group. It gives each region a factor that reflects how much water remains available after the needs of people and ecosystems are met. Wattnet uses the AWARE 2.0 factors for each zone, one per month, on a scale up to 100. **The higher the factor, the scarcer the water.**

## Calculation

$$
\text{Water impact} = \text{Water footprint} \times \frac{\text{AWARE factor}}{100}
$$

The water footprint is expressed in litres per kWh (see [Footprint Factors](footprint-factors.md)) and the water impact in **stress-litres per kWh**. Water impact is calculated with the operational water footprint and the factor of the zone for the month in question.

For example, the same footprint of 2 L/kWh in Spain results in:

| Month | AWARE factor | Water impact (stress-L/kWh) |
| --- | --- | --- |
| January | 9.36 | 0.19 |
| July | 81.6 | 1.63 |

## Imported Electricity

The electricity consumed in a zone may have been generated elsewhere, and the water was consumed where it was generated. The water impact of the consumed electricity therefore applies the scarcity factor of each **zone of origin**, weighted by its share of the consumption (see [Flow Tracing](flow-tracing.md)).

## What About Carbon?

Greenhouse gases have the same effect on the climate wherever they are emitted, so carbon needs no regional adjustment: the carbon impact is equal to the carbon footprint.

## Data Files

The AWARE 2.0 factors used by Wattnet are published at [github.com/wattnet/wattnet-data/tree/main/impact](https://github.com/wattnet/wattnet-data/tree/main/impact).

## Reference

J. Iglesias Blanco, I. Heredia, M. Castrillo, A. Tsaregorodtsev, M. Ezzeddine and Á. López García, "GreenDirector: carbon- and water-aware workload placement for sustainable computing", 2026. [arXiv:2609.12602](https://arxiv.org/abs/2609.12602)
