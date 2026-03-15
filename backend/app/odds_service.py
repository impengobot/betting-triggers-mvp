from typing import List, Dict, Optional
from .settings import get_settings
from .providers import get_provider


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
