from typing import Optional, Dict, Any


def _spread_market(book: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    for m in book.get("markets", []):
        if m.get("key") == "spreads":
            return m
    return None


def extract_home_spread(selected_book: Dict[str, Any], home_team: str) -> Optional[float]:
    if not selected_book:
        return None
    market = _spread_market(selected_book)
    if not market:
        return None

    for out in market.get("outcomes", []):
        if out.get("name") == home_team and out.get("point") is not None:
            try:
                return float(out.get("point"))
            except Exception:
                return None
    return None
