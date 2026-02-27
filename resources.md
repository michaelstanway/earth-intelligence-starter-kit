# Earth Intelligence Agent — Resources

## Satellite Data (Free)

| Dataset | Resolution | Revisit | Access |
|---------|-----------|---------|--------|
| Sentinel-2 | 10m, 13 bands | 5 days | [Planetary Computer](https://planetarycomputer.microsoft.com/) (no key needed) |
| Landsat 8/9 | 30m, 11 bands | 16 days | [USGS EarthExplorer](https://earthexplorer.usgs.gov/) / [GEE](https://earthengine.google.com/) |
| Sentinel-1 | 10m, SAR | 6 days | [Copernicus](https://dataspace.copernicus.eu/) |
| VIIRS | 375m, nighttime lights | Daily | [NASA LAADS](https://ladsweb.modaps.eosdis.nasa.gov/) |
| MODIS | 250m-1km | Daily | [NASA Earthdata](https://www.earthdata.nasa.gov/) |

## Real-World Events APIs

| Source | What | Auth | URL |
|--------|------|------|-----|
| USGS Earthquakes | Real-time global earthquakes with lat/lon | Free, no key | [earthquake.usgs.gov](https://earthquake.usgs.gov/earthquakes/feed/) |
| NewsAPI | Headlines from 80k+ sources | Free tier (100 req/day) | [newsapi.org](https://newsapi.org/) |
| Open-Meteo | Weather forecasts + historical data | Free, no key | [open-meteo.com](https://open-meteo.com/) |
| GDACS | Global disaster alerts | Free, no key | [gdacs.org](https://www.gdacs.org/) |

## Financial & Commodity Data

| Source | What | Auth | Python |
|--------|------|------|--------|
| Yahoo Finance | Stocks, commodities, forex | Free | `pip install yfinance` |
| Alpha Vantage | Time series, forex, crypto | Free key (25 req/day) | [alphavantage.co](https://www.alphavantage.co/) |
| FRED | Economic indicators | Free key | `pip install fredapi` |

## Weather

| Source | What | Auth | URL |
|--------|------|------|-----|
| OpenWeatherMap | Current + forecast | Free key (1000 req/day) | [openweathermap.org](https://openweathermap.org/api) |
| Open-Meteo | Historical + forecast | Free, no key | [open-meteo.com](https://open-meteo.com/) |

## Geographic & Infrastructure

| Source | What | Auth | URL |
|--------|------|------|-----|
| OpenStreetMap | Roads, buildings, land use | Free | [overpass-api.de](https://overpass-api.de/) |
| Nominatim | Geocoding (name → coordinates) | Free | [nominatim.openstreetmap.org](https://nominatim.openstreetmap.org/) |
| MarineTraffic | Ship positions (AIS) | Limited free | [marinetraffic.com](https://www.marinetraffic.com/) |

## Useful Python Libraries

```bash
# Satellite data access
pip install pystac-client planetary-computer rasterio rioxarray

# Data and analysis  
pip install numpy pandas scikit-learn matplotlib

# Geospatial
pip install geopy folium shapely geopandas

# LLM agents
pip install anthropic openai langchain

# Financial data
pip install yfinance

# Web scraping (be respectful of rate limits)
pip install requests beautifulsoup4
```

## Spectral Indices Cheat Sheet

| Index | Formula | Detects |
|-------|---------|---------|
| NDVI | (B08 - B04) / (B08 + B04) | Vegetation health |
| NDWI | (B03 - B08) / (B03 + B08) | Water bodies |
| NBR | (B08 - B12) / (B08 + B12) | Burn scars |
| NDBI | (B11 - B08) / (B11 + B08) | Built-up areas |
| MNDWI | (B03 - B11) / (B03 + B11) | Modified water index |
| EVI | 2.5 * (B08-B04) / (B08 + 6*B04 - 7.5*B02 + 1) | Enhanced vegetation |

## Sentinel-2 Band Reference

| Band | Wavelength | Resolution | Use |
|------|-----------|------------|-----|
| B02 | 490nm (Blue) | 10m | True color, water |
| B03 | 560nm (Green) | 10m | True color, vegetation |
| B04 | 665nm (Red) | 10m | True color, vegetation |
| B05 | 705nm (Red Edge) | 20m | Vegetation stress |
| B06 | 740nm (Red Edge) | 20m | Vegetation classification |
| B07 | 783nm (Red Edge) | 20m | Vegetation water content |
| B08 | 842nm (NIR) | 10m | Vegetation, NDVI |
| B8A | 865nm (NIR) | 20m | Vegetation, water vapor |
| B11 | 1610nm (SWIR) | 20m | Moisture, burn scars |
| B12 | 2190nm (SWIR) | 20m | Geology, moisture |
