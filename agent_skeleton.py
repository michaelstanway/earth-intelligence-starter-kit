"""
Earth Intelligence Agent — Skeleton
TCC Track | UK AI Agent Hack Ep.4 | March 2026

This is a starting point for your agent. Fill in the methods with your logic.
Run with: python agent_skeleton.py
"""

import time
import json
import requests
import numpy as np
from datetime import datetime, timedelta
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any


@dataclass
class Event:
    """A real-world event detected by the Watch step."""
    title: str
    source: str
    location: Optional[str] = None
    lat: Optional[float] = None
    lon: Optional[float] = None
    timestamp: Optional[str] = None
    raw_data: Dict[str, Any] = field(default_factory=dict)


@dataclass
class SatelliteData:
    """Satellite imagery retrieved by the Navigate step."""
    item_id: str
    datetime: str
    bbox: List[float]
    bands: Dict[str, np.ndarray] = field(default_factory=dict)


@dataclass
class Insight:
    """An actionable insight produced by the Analyze step."""
    summary: str
    confidence: float  # 0-1
    customer: str  # Who would pay for this?
    evidence: Dict[str, Any] = field(default_factory=dict)
    satellite_data: Optional[SatelliteData] = None
    source_event: Optional[Event] = None


class EarthIntelligenceAgent:
    """
    An autonomous agent that:
    1. Watches real-world data streams for interesting events
    2. Triggers when an event could be enriched with satellite data
    3. Navigates to relevant satellite imagery
    4. Analyzes the imagery (building tools if needed)
    5. Delivers actionable intelligence to a customer
    6. Improves based on results
    """

    def __init__(self, name: str = "Earth Intelligence Agent"):
        self.name = name
        self.memory: List[Dict] = []  # Agent's memory of past analyses
        self.analytics_registry: Dict[str, callable] = {}  # Available analysis functions
        self.run_count = 0

        # Register default analytics
        self._register_default_analytics()
        print(f"[{self.name}] Initialized with {len(self.analytics_registry)} analytics tools")

    def _register_default_analytics(self):
        """Register built-in analysis functions. Add your own!"""
        self.analytics_registry["ndvi"] = self._analyze_ndvi
        self.analytics_registry["water_detection"] = self._analyze_water
        # TODO: Add your own analytics here
        # self.analytics_registry["my_custom_analysis"] = self._my_analysis

    # ==================== STEP 1: WATCH ====================

    def watch(self) -> List[Event]:
        """
        Monitor real-world data sources for interesting events.

        TODO: Add your data sources here. Examples:
        - News APIs (GDELT, NewsAPI)
        - Stock prices (yfinance)
        - Weather alerts (OpenWeatherMap)
        - Disaster reports (ReliefWeb, GDACS)
        - Social media
        - Custom data feeds
        """
        events = []

        # Example: Pull from GDELT (free, no API key)
        try:
            url = "https://api.gdeltproject.org/api/v2/doc/doc"
            params = {
                "query": "flood OR wildfire OR earthquake",  # TODO: Customize
                "mode": "artlist",
                "maxrecords": 10,
                "format": "json",
                "sort": "datedesc",
            }
            resp = requests.get(url, params=params, timeout=10)
            data = resp.json()

            for article in data.get("articles", [])[:5]:
                events.append(Event(
                    title=article.get("title", ""),
                    source=article.get("domain", ""),
                    timestamp=article.get("seendate", ""),
                    raw_data=article,
                ))
        except Exception as e:
            print(f"  [Watch] GDELT error: {e}")

        # TODO: Add more data sources
        # events += self._watch_stock_prices()
        # events += self._watch_weather_alerts()

        print(f"  [Watch] Found {len(events)} events")
        return events

    # ==================== STEP 2: TRIGGER ====================

    def trigger(self, events: List[Event]) -> List[Event]:
        """
        Filter events to those worth investigating with satellite data.

        TODO: Implement your filtering logic. Consider:
        - Does this event have a geographic location?
        - Would satellite imagery add value?
        - Is this event recent enough for current imagery to be relevant?
        - Is this worth the cost of analysis?
        """
        triggered = []

        for event in events:
            # TODO: Replace with your logic
            # For now, trigger on everything that has a location
            if event.lat and event.lon:
                triggered.append(event)
            elif event.location:
                # TODO: Geocode the location (use geopy)
                triggered.append(event)

        print(f"  [Trigger] {len(triggered)}/{len(events)} events triggered")
        return triggered

    # ==================== STEP 3: NAVIGATE ====================

    def navigate(self, event: Event) -> Optional[SatelliteData]:
        """
        Find and retrieve relevant satellite imagery for an event.

        TODO: Implement satellite data retrieval. Consider:
        - Which satellite dataset is best for this event?
        - What date range to search?
        - What cloud cover threshold?
        - Do you need before/after imagery?
        """
        from pystac_client import Client
        import planetary_computer

        if not event.lat or not event.lon:
            print(f"  [Navigate] No coordinates for: {event.title[:50]}")
            return None

        try:
            catalog = Client.open(
                "https://planetarycomputer.microsoft.com/api/stac/v1",
                modifier=planetary_computer.sign_inplace,
            )

            buffer = 0.05  # ~5km around the point
            bbox = [event.lon - buffer, event.lat - buffer,
                    event.lon + buffer, event.lat + buffer]

            search = catalog.search(
                collections=["sentinel-2-l2a"],
                bbox=bbox,
                datetime=f"{(datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')}/{datetime.now().strftime('%Y-%m-%d')}",
                query={"eo:cloud_cover": {"lt": 30}},
                max_items=1,
            )

            items = list(search.items())
            if items:
                item = items[0]
                print(f"  [Navigate] Found image: {item.datetime.strftime('%Y-%m-%d')}")
                return SatelliteData(
                    item_id=item.id,
                    datetime=str(item.datetime),
                    bbox=bbox,
                )
            else:
                print(f"  [Navigate] No images found")
                return None

        except Exception as e:
            print(f"  [Navigate] Error: {e}")
            return None

    # ==================== STEP 4: ANALYZE ====================

    def analyze(self, event: Event, sat_data: SatelliteData) -> Optional[Insight]:
        """
        Run analytics on satellite data to extract insights.

        TODO: This is where your agent's intelligence lives.
        - What analytics should you run for this type of event?
        - Can you build new analytics on the fly?
        - How do you validate results?
        """
        # TODO: Choose analytics based on event type
        # For now, run NDVI as a default
        analysis_type = "ndvi"  # TODO: Make this intelligent

        if analysis_type in self.analytics_registry:
            result = self.analytics_registry[analysis_type](sat_data)
        else:
            # TODO: Build a new analysis tool on the fly!
            print(f"  [Analyze] No tool for '{analysis_type}' — consider building one")
            result = None

        if result:
            return Insight(
                summary=result.get("summary", "Analysis complete"),
                confidence=result.get("confidence", 0.5),
                customer=result.get("customer", "Unknown"),
                evidence=result,
                satellite_data=sat_data,
                source_event=event,
            )
        return None

    def _analyze_ndvi(self, sat_data: SatelliteData) -> Dict:
        """Built-in NDVI analysis."""
        # TODO: Load actual bands and compute NDVI
        return {
            "type": "ndvi",
            "summary": f"NDVI analysis for {sat_data.bbox}",
            "confidence": 0.7,
            "customer": "Agricultural insurers",
        }

    def _analyze_water(self, sat_data: SatelliteData) -> Dict:
        """Built-in water detection."""
        # TODO: Load actual bands and compute NDWI
        return {
            "type": "water_detection",
            "summary": f"Water detection for {sat_data.bbox}",
            "confidence": 0.6,
            "customer": "Flood response teams",
        }

    # ==================== STEP 5: DELIVER ====================

    def deliver(self, insight: Insight):
        """
        Package and deliver the insight to the right customer.

        TODO: How does your agent deliver value?
        - Email report?
        - Dashboard update?
        - API call?
        - Slack message?
        - PDF report?
        """
        print(f"  [Deliver] Insight for {insight.customer}:")
        print(f"    Summary: {insight.summary}")
        print(f"    Confidence: {insight.confidence:.0%}")
        print(f"    Evidence: {json.dumps({k: str(v)[:50] for k, v in insight.evidence.items()}, indent=6)}")

        # TODO: Actually deliver to customer
        # send_email(insight.customer, format_report(insight))
        # update_dashboard(insight)
        # call_api(insight)

    # ==================== STEP 6: IMPROVE ====================

    def improve(self, insight: Optional[Insight]):
        """
        Learn from this run and improve for next time.

        TODO: How does your agent get better?
        - Track which analytics produced useful results
        - Learn which event types lead to valuable insights
        - Adjust trigger thresholds based on outcomes
        - Build new analytics tools when existing ones fail
        - Refine prompts if using LLMs
        """
        self.run_count += 1

        if insight:
            self.memory.append({
                "run": self.run_count,
                "event": insight.source_event.title if insight.source_event else None,
                "analysis": insight.evidence.get("type"),
                "confidence": insight.confidence,
                "customer": insight.customer,
                "timestamp": datetime.now().isoformat(),
            })

        # TODO: Analyze your memory to find patterns
        # TODO: Adjust strategy based on what's worked
        # TODO: Build new tools if you're missing capabilities

        print(f"  [Improve] Run #{self.run_count} complete. Memory: {len(self.memory)} insights stored.")

    # ==================== MAIN LOOP ====================

    def run_once(self):
        """Run one complete cycle of the agent loop."""
        print(f"\n{'='*60}")
        print(f"[{self.name}] Starting run #{self.run_count + 1}")
        print(f"{'='*60}")

        # 1. Watch
        events = self.watch()

        # 2. Trigger
        triggered = self.trigger(events)

        # 3-5. For each triggered event: Navigate → Analyze → Deliver
        insight = None
        for event in triggered[:3]:  # Limit to top 3 events per run
            print(f"\n  Processing: {event.title[:60]}...")

            sat_data = self.navigate(event)
            if sat_data:
                insight = self.analyze(event, sat_data)
                if insight:
                    self.deliver(insight)

        # 6. Improve
        self.improve(insight)

    def run_continuous(self, interval_seconds: int = 300, max_runs: int = 10):
        """Run the agent continuously."""
        print(f"Starting continuous mode: every {interval_seconds}s, max {max_runs} runs")
        for i in range(max_runs):
            self.run_once()
            if i < max_runs - 1:
                print(f"\nSleeping {interval_seconds}s until next run...")
                time.sleep(interval_seconds)


# ==================== RUN ====================

if __name__ == "__main__":
    agent = EarthIntelligenceAgent(name="My Agent")
    agent.run_once()

    # To run continuously:
    # agent.run_continuous(interval_seconds=60, max_runs=5)
