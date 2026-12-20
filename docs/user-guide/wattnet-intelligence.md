---
tags:
  - Dashboard
  - Wattnet Intelligence
---

# Wattnet Intelligence

Wattnet Intelligence is the AI assistant of the [Wattnet Dashboard](https://dashboard.wattnet.eu), currently in beta. Ask about Europe's electricity data in plain language, or tell it what to show on the map. It needs no account. Open it with the robot button at the bottom left of the map.

![Wattnet Intelligence answering why the carbon footprint of Poland is high](../assets/images/dashboard/wattnet-intelligence.webp)

## Show something on the map

Name a zone, a metric or some dates, and the map and the zone panel change to match.

- "Show Spain's carbon footprint, last 7 days"
- "Show France's water footprint today"

## Ask about the data

| What you can ask | Example |
| --- | --- |
| Which zones are cleanest or dirtiest, and comparisons between zones | "Which zone had the lowest carbon footprint today?" |
| The average footprint and electricity mix of a zone | "What is France's average water footprint today?" |
| Whether two series are related: the footprint of a zone or the generation of a technology | "Is wind generation related to the carbon footprint in Germany this month?" |

Under each answer, **Data used** shows the figures it was written from. Footprints in answers are life-cycle. If you give no dates, the assistant uses the last 7 days.

## What to keep in mind

- Each question stands on its own: the assistant does not remember the previous ones, so name the zone and the dates again.
- It works with measured data up to today, not with the forecast.
- It only answers about the zones and data of the dashboard.
- Answers are written by an AI model and can be wrong. Check anything important against the data.
- The assistant may be unavailable at times. The map and the data keep working.

## Your questions and AI4EOSC

The assistant runs on the LLM service of [AI4EOSC](https://ai4eosc.eu). Your question is sent to that service to choose which data to look up and to write the answer. Do not include personal or sensitive information. See the [Privacy Policy](https://wattnet.eu/privacy) and the [Terms of Service](https://wattnet.eu/terms), which also cover attribution.
