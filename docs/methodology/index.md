# Methodology

This section documents how Wattnet calculates the environmental cost of electricity, from the data published by grid operators to the metrics you get from the dashboard and the API.

## How It Works

```mermaid
graph LR
    A(Grid<br>data) --> B(Data<br>cleaning)
    B --> C(Flow<br>tracing)
    C --> D(Carbon and<br>water footprint)
    D --> E(Water<br>impact)
    D --> F(Environmental<br>score)
    E --> F
    G[/Footprint<br>factors/] -.-> D
    H[/AWARE 2.0<br>factors/] -.-> E
    I[/JRC<br>weights/] -.-> F
```

1. Wattnet collects the generation, load and cross-border flows of each zone every 15 minutes.
2. It detects wrong values and estimates the missing ones.
3. Flow tracing determines where the electricity consumed in each zone was generated.
4. Applying the factors of each production type gives the carbon and water footprint.
5. The water footprint is weighted by local water scarcity to obtain the water impact.
6. Carbon footprint and water impact are combined into the environmental score.

## Pages

<div class="grid cards cards--linked cards--2col cards--plain" markdown>

- :material-database-import-outline: **[Datasources](datasources.md)**

    The external data providers Wattnet relies on: ENTSO-E, Elexon and EPIAS.

- :material-map-outline: **[Zone Definition](zone-definition.md)**

    How Wattnet defines the spatial and temporal granularity of the zones it reports on.

- :material-check-decagram-outline: **[Data Quality](data-quality.md)**

    How wrong and missing data are detected and estimated.

- :material-transit-connection-variant: **[Flow Tracing](flow-tracing.md)**

    How Wattnet finds where the electricity consumed in each zone was generated.

- :material-lightning-bolt: **[Production Types](production-types.md)**

    The generation technologies Wattnet distinguishes, with their colour and icon.

- :material-leaf: **[Footprint Factors](footprint-factors.md)**

    The carbon intensity and water consumption factors applied per production type, with sources.

- :material-water: **[Water Impact](water-impact.md)**

    How water consumption is weighted by local water scarcity.

- :material-gauge: **[Environmental Score](environmental-score.md)**

    How carbon and water are combined into a single number.

- :material-chart-timeline-variant: **[Forecasting](forecasting.md)**

    How footprints are predicted up to 72 hours ahead.

</div>

## How to Cite

If you use Wattnet in your research, please cite:

M. Castrillo, J. Iglesias Blanco, J. Sáinz-Pardo Díaz and Á. López García, "Wattnet: Matching electricity consumption with low-carbon, low-water footprint energy supply", *Sustainable Computing: Informatics and Systems*, vol. 52, 101473, 2026. [doi:10.1016/j.suscom.2026.101473](https://doi.org/10.1016/j.suscom.2026.101473)

For the water impact and the environmental score:

J. Iglesias Blanco, I. Heredia, M. Castrillo, A. Tsaregorodtsev, M. Ezzeddine and Á. López García, "GreenDirector: carbon- and water-aware workload placement for sustainable computing", 2026. [arXiv:2609.12602](https://arxiv.org/abs/2609.12602)
