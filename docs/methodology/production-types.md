---
icon: material/lightning-bolt
tags:
  - Methodology
  - Production types
---

# Production Types

A production type is the technology or fuel that generates the electricity. Wattnet groups the production types published by the [datasources](datasources.md) into the types below, and uses them to report generation and to apply the [footprint factors](footprint-factors.md). Each type has its own colour and icon.

The value under each name is what you pass as `production_type` when querying the [API](../user-guide/api/api-usage.md).

| | Production type | Class | ENTSO-E production types | Description |
| :-: | --- | --- | --- | --- |
| :lucide-leaf:{ .gen .gen--biomass } | Biomass<br>`biomass` | Renewable | Biomass | Burning organic matter, such as wood, crop residues or biogas. |
| :lucide-pickaxe:{ .gen .gen--coal } | Coal<br>`coal` | Non-renewable | Fossil Brown coal/Lignite<br>Fossil Hard coal<br>Fossil Peat | Burning coal, lignite or peat. |
| :lucide-flame:{ .gen .gen--gas } | Gas<br>`gas` | Non-renewable | Fossil Gas<br>Fossil Coal-derived gas | Burning natural gas or gas derived from coal. |
| :lucide-mountain:{ .gen .gen--geothermal } | Geothermal<br>`geothermal` | Renewable | Geothermal | Heat from the Earth's interior. |
| :lucide-arrow-up-down:{ .gen .gen--hydro_pumped_storage } | Hydro Pumped Storage<br>`hydro_pumped_storage` | Storage | Hydro Pumped Storage | Water pumped uphill and released later to generate electricity. |
| :wattnet-dam:{ .gen .gen--hydro_reservoir } | Hydro Reservoir<br>`hydro_reservoir` | Renewable | Hydro Water Reservoir | Hydropower from water stored behind a dam. |
| :lucide-waves:{ .gen .gen--hydro_river } | Hydro River<br>`hydro_river` | Renewable | Hydro Run-of-river and poundage | Hydropower from the flow of a river, with little or no storage. |
| :lucide-waves-arrow-up:{ .gen .gen--marine } | Marine<br>`marine` | Renewable | Marine | Energy from tides, waves or ocean currents. |
| :lucide-atom:{ .gen .gen--nuclear } | Nuclear<br>`nuclear` | Non-renewable | Nuclear | Heat from nuclear fission. |
| :lucide-droplet:{ .gen .gen--oil } | Oil<br>`oil` | Non-renewable | Fossil Oil<br>Fossil Oil shale | Burning oil products or oil shale. |
| :lucide-ellipsis:{ .gen .gen--other } | Other<br>`other` | Non-renewable | Other | Non-renewable sources that fit no other type. |
| :lucide-sprout:{ .gen .gen--other_renewable } | Other Renewable<br>`other_renewable` | Renewable | Other renewable | Renewable sources that fit no other type. |
| :lucide-sun:{ .gen .gen--solar } | Solar<br>`solar` | Renewable | Solar | Sunlight, mainly through photovoltaic panels. |
| :lucide-trash:{ .gen .gen--waste } | Waste<br>`waste` | Non-renewable | Waste | Incineration of waste. |
| :lucide-wind:{ .gen .gen--wind_offshore } | Wind Offshore<br>`wind_offshore` | Renewable | Wind Offshore | Wind turbines at sea. |
| :lucide-fan:{ .gen .gen--wind_onshore } | Wind Onshore<br>`wind_onshore` | Renewable | Wind Onshore | Wind turbines on land. |

!!! note "Storage"

    Hydro Pumped Storage appears in the generation data, but it is left out of the footprint calculation and has no footprint factor, because it returns electricity that was generated earlier. Other energy storage published by the datasources is not considered.
