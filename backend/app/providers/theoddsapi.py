from typing import List, Dict
import httpx
from .base import OddsProvider


class TheOddsAPIProvider(OddsProvider):
    name = "theoddsapi"

    def __init__(self, settings: dict):
        self.settings = settings
        self.api_key = settings.get("odds_api_key", "")
        self.sport = settings.get("odds_sport_key", "basketball_ncaab")
        self.regions = settings.get("regions", "us")
        self.markets = settings.get("markets", "h2h,spreads,totals")

    def fetch_events(self) -> List[Dict]:
        if not self.api_key:
            raise ValueError("ODDS_API_KEY is missing")

        url = f"https://api.the-odds-api.com/v4/sports/{self.sport}/odds"
        params = {
            "apiKey": self.api_key,
            "regions": self.regions,
            "markets": self.markets,
            "oddsFormat": "american",
        }

        with httpx.Client(timeout=20) as client:
            r = client.get(url, params=params)
            r.raise_for_status()
            raw = r.json()

        normalized = []
        for ev in raw:
            game = {
                "game_id": ev.get("id"),
                "home_team": ev.get("home_team"),
                "away_team": ev.get("away_team"),
                "commence_time": ev.get("commence_time"),
                "bookmakers": [],
            }
            for b in ev.get("bookmakers", []):
                game["bookmakers"].append(
                    {
                        "book": (b.get("key") or "").lower(),
                        "title": b.get("title"),
                        "last_update": b.get("last_update"),
                        "markets": b.get("markets", []),
                    }
                )
            normalized.append(game)

        return normalized
