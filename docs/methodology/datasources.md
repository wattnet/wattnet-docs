---
tags:
    - Methodology
    - Data sources
---

# Energy Datasources

## ENTSO-E

ENTSO-E is the European Network of Transmission System Operators for Electricity. Its [Transparency Platform](https://transparency.entsoe.eu/) publishes free electricity market and system data from across Europe, and is Wattnet's main data source.

#### Used Data

The following data is used from the ENTSO-E Transparency Platform:

- **Actual Generation per Production Type [16.1.B&C]:** Actual aggregated
  Net generation output (MW) per market time unit and per production type.
  The information shall be published no later than one hour after the
  operational period.
    - **Specification of calculation:** The actual generation shall be
      computed as the average of all available instantaneous Net generation
      output values on each market time unit. If a net generation output is
      not known, it shall be estimated. The actual generation of
      small-scale units might be estimated if no real-time measurement
      devices exist.
    - **Primary owner of the data:** Owners of generation units or TSOs.
    - **Publication deadline for ENTSO-E:** H+1 following the concerned MTU.

- **Actual Total Load [6.1.A]:** Total electricity demand (MW) per bidding zone and market time unit.
    - **Primary owner of the data:** TSOs.

- **Physical Flows [12.1.G]:** Physical flows between bidding zones per
  market time unit as closely as possible to real time and at the latest
  H+1 after the end of the application period. Physical flow is defined as
  the measured power between neighbouring bidding zones.
    - **Specification of calculation:** Average netted values (in MW).
      Values are netted over the period of measurement.
    - **Primary owner of the data:** TSOs.
    - **Publication deadline for ENTSO-E:** At the latest H+1 after the end
      of the operating period.

> API documentation: [https://documenter.getpostman.com/view/7009892/2s93JtP3F6](https://documenter.getpostman.com/view/7009892/2s93JtP3F6)

## Elexon (United Kingdom)

This platform collects and publishes detailed operational data on the
British electricity system, ensuring consistency with the temporal and
technical resolution of the ENTSO-E Transparency Platform.

#### Used Data

Elexon's Insights Solution (BMRS) API only covers generation and demand for
the Great Britain zone. Cross-border physical flows are not available from
Elexon, so imports and exports for Great Britain are instead sourced from
the [ENTSO-E Transparency Platform](#entso-e). Northern Ireland is not
covered by Elexon at all; it is sourced entirely from ENTSO-E, since it
belongs to the Ireland bidding zone rather than the GB one (see [Zone
Definition](zone-definition.md#regional-examples)).

The following data is used from the Elexon Insights Solution API:

- **Actual Generation per Production Type:** Actual generation output (MW)
  per fuel type, at half-hourly resolution.
    - **Primary owner of the data:** NESO / BSC generation reporting.

- **Actual Total Load (dataset B0610):** Actual total system demand (MW)
  at half-hourly resolution.
    - **Primary owner of the data:** NESO.

## EPIAS (Turkey)

EPİAŞ (Enerji Piyasaları İşletme A.Ş. / Energy Exchange Istanbul) operates
Turkey's wholesale electricity market and publishes system data through
its Transparency Platform (Şeffaflık Platformu).

#### Used Data

EPIAS only covers generation and consumption for the Turkey (TR) zone.
Cross-border physical flows are not available from EPIAS, so imports and
exports for Turkey are instead sourced from the [ENTSO-E Transparency
Platform](#entso-e).

The following data is used from the EPIAS Transparency Platform:

- **Actual Generation per Production Type:** Actual real-time generation
  output (MW) per fuel type, at hourly resolution.
    - **Primary owner of the data:** EPIAS.

- **Actual Consumption (Load):** Actual real-time system consumption (MW)
  at hourly resolution.
    - **Primary owner of the data:** EPIAS.
