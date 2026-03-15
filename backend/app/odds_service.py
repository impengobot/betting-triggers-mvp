from typing import List, Dict, Optional
from .settings import get_settings
from .providers import get_provider
from .odds_utils import extract_home_spread


def fetch_odds() -> Dict:
    settings = get_settings()
    provider = get_provider(settings["odds_provider"], settings)
    events = provider.fetch_events()
    return {
        "provider": provider.name,
        "sport": settings["odds_sport_key"],
        "count": len(events),
        "events": events,
    }


def select_book_for_event(event: Dict, preferred_book: str) -> Dict:
    books = event.get("bookmakers", [])
    preferred = next((b for b in books if b.get("book") == preferred_book), None)
    selected = preferred or (books[0] if books else None)
    return {
        "game_id": event.get("game_id"),
        "home_team": event.get("home_team"),
        "away_team": event.get("away_team"),
        "selected_book": selected,
        "used_preferred": bool(preferred),
    }


def preferred_snapshot(events: List[Dict], preferred_book: Optional[str] = None) -> Dict:
    settings = get_settings()
    preferred = (preferred_book or settings["preferred_book"]).lower()
    selected = [select_book_for_event(e, preferred) for e in events]
    return {
        "preferred_book": preferred,
        "games": selected,
    }


def live_summary(events: List[Dict], preferred_book: Optional[str] = None) -> Dict:
    selected = preferred_snapshot(events, preferred_book=preferred_book)
    games = []
    for g in selected["games"]:
        spread = extract_home_spread(g.get("selected_book"), g.get("home_team"))
        games.append(
            {
                "game_id": g.get("game_id"),
                "home_team": g.get("home_team"),
                "away_team": g.get("away_team"),
                "book": (g.get("selected_book") or {}).get("book"),
                "home_spread": spread,
                "used_preferred": g.get("used_preferred"),
            }
        )
    return {"preferred_book": selected["preferred_book"], "games": games}
