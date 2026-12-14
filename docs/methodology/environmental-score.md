---
tags:
  - Methodology
  - Environmental score
---

# Environmental Score

The environmental score combines carbon and water into a single number from 0 to 100, to compare zones at a glance. **The higher the score, the better.**

## Calculation

$$
\text{Score} = 100 \times \left[ 0.71 \times (1 - C) + 0.29 \times (1 - W) \right]
$$

where:

- $C$ is the [carbon footprint](footprint-factors.md) of the zone, normalised between 0 and 1.
- $W$ is the [water impact](water-impact.md) of the zone, normalised between 0 and 1.
- The weights, 0.71 for carbon and 0.29 for water, are derived from the Environmental Footprint weighting factors of the European Commission's Joint Research Centre (JRC).

Both values are normalised against all the zones in the same time interval:

$$
\text{normalised value} = \frac{\text{value} - \text{minimum}}{\text{maximum} - \text{minimum}}
$$

so the zone with the lowest value gets 0 and the zone with the highest gets 1. The score uses the operational scope, and is calculated both for the electricity generated in each zone and for the electricity consumed in it, including imports.

## How to Read It

!!! warning "The score is relative"

    It ranks each zone against the others at a given moment. A score of 100 means being the best zone on both carbon and water in that interval, not having zero impact.

    A change in the score of a zone can come from the zone itself or from the rest of the zones. To follow how the electricity of a zone evolves over time, use its carbon footprint and water impact instead.

## Reference

J. Iglesias Blanco, I. Heredia, M. Castrillo, A. Tsaregorodtsev, M. Ezzeddine and Á. López García, "GreenDirector: carbon- and water-aware workload placement for sustainable computing", 2026. [arXiv:2609.12602](https://arxiv.org/abs/2609.12602)
