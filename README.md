# Earth Intelligence Agent — Starter Kit

### TCC Track | UK AI Agent Hack Ep.4 | March 2026

Build an autonomous AI agent that monitors the real world, navigates to satellite imagery, analyzes what it finds, and delivers actionable intelligence.

## What's in here

| File | What it does |
|------|-------------|
| `getting-started.ipynb` | **Start here.** Jupyter notebook: load Sentinel-2 data, compute NDVI, run change detection, full flood analysis example, ML-based image quality assessment. Run in Google Colab or locally. |
| `agent_skeleton.py` | Python skeleton for your agent — Watch/Navigate/Analyze/Deliver loop ready to fill in. |
| `resources.md` | All the free APIs, data sources, Python libraries, and spectral indices you'll need. |
| `TCC-Challenge-Brief.pdf` | One-page challenge brief. |

## Quick start

**Option 1 — Google Colab (easiest)**
1. Upload `getting-started.ipynb` to [Google Colab](https://colab.research.google.com/)
2. Run all cells — everything installs automatically
3. Start building from there

**Option 2 — Local**
```bash
pip install pystac-client planetary-computer rasterio rioxarray matplotlib numpy requests
jupyter notebook getting-started.ipynb
```

No API keys needed. All satellite data comes from [Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/) (free).

## The challenge

Your agent should:

1. **Watch** — Monitor real-world data streams (news, weather, prices, disaster feeds)
2. **Navigate** — Find and retrieve relevant satellite imagery automatically
3. **Analyze** — Run detection, classification, change analysis (build your own tools if needed)
4. **Deliver** — Package insight for a specific customer in a format they can act on
5. **Improve** — Learn from results and get better over time

## What the starter notebook covers

- Searching and loading Sentinel-2 multispectral imagery (13 bands, 10m resolution)
- True color, false color, and NIR display
- NDVI (vegetation health index)
- Change detection between two dates
- Full flood analysis: N'Djamena floods (Oct 2024) — before/after NDVI + NDWI
- Automated image quality assessment using Scene Classification Layer (SCL)
- Helper functions ready to copy into your agent

## Judging criteria

| Weight | Criterion |
|--------|-----------|
| 35% | **Technical Implementation** — Does it work on real data? Handles noise, clouds, edge cases? |
| 30% | **Business Case & Discovery** — Real customer, real problem? Unexpected EO use case? |
| 20% | **Self-Improvement** — Does the agent get better over time? |
| 15% | **Multi-Source Intelligence** — How many data types fused? |

## Prize

**£1,000** top prize. Top performers fast-tracked for interviews at The Compression Company.

## Useful links

- [Planetary Computer](https://planetarycomputer.microsoft.com/) — Free satellite data
- [USGS Earthquakes](https://earthquake.usgs.gov/earthquakes/feed/) — Real-time quakes
- [Open-Meteo](https://open-meteo.com/) — Free weather API
- [GDACS](https://www.gdacs.org/) — Global disaster alerts
- [OpenStreetMap / Overpass](https://overpass-api.de/) — Roads, buildings, land use
- [NewsAPI](https://newsapi.org/) — Headlines (free tier)

See `resources.md` for the full list.

---

**The Compression Company** — Neural compression for Earth observation satellites.
[thecompressioncompany.com](https://thecompressioncompany.com)
