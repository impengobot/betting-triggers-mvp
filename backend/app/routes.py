from fastapi import APIRouter, Query, HTTPException
from .models import TeamStats, GameState, OddsSnapshot
from .engine import evaluate
from .priors import SEED_PRIORS
from .odds_service import fetch_odds, preferred_snapshot, live_summary
from .settings import get_settings
from .alerting import send_telegram_alert, get_alert_history

router = APIRouter()


@router.get("/health")
def health():
    return {"ok": True}


@router.get("/config")
def config():
    s = get_settings()
    return {
        "odds_provider": s["odds_provider"],
        "odds_sport_key": s["odds_sport_key"],
        "preferred_book": s["preferred_book"],
        "has_api_key": bool(s["odds_api_key"]),
    }


@router.get("/priors")
def priors():
    return SEED_PRIORS


@router.get("/games/sample")
def sample_games():
    return [
        {
            "game_id": "sec-final-1",
            "home": "Vanderbilt",
            "away": "Arkansas",
            "home_score": 34,
            "away_score": 38,
            "minute": 20,
        }
    ]


@router.post("/triggers/evaluate")
def eval_trigger(payload: dict):
    game = GameState(**payload["game"])
    odds = OddsSnapshot(**payload["odds"])
    home_stats = TeamStats(**payload["home_stats"])
    away_stats = TeamStats(**payload["away_stats"])
    return evaluate(game, odds, home_stats, away_stats)


@router.get("/odds/fetch")
def odds_fetch():
    try:
        return fetch_odds()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/odds/preferred")
def odds_preferred(preferred_book: str | None = Query(default=None)):
    try:
        snapshot = fetch_odds()
        return preferred_snapshot(snapshot["events"], preferred_book=preferred_book)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/alerts/test")
def alerts_test():
    ok = send_telegram_alert("✅ Betting Triggers MVP test alert is working.")
    return {"sent": ok}


@router.get("/alerts/history")
def alerts_history(limit: int = Query(default=50, ge=1, le=200)):
    items = get_alert_history()
    return {"count": len(items[-limit:]), "items": items[-limit:]}


@router.get("/odds/live-summary")
def odds_live_summary(preferred_book: str | None = Query(default=None)):
    try:
        snapshot = fetch_odds()
        return live_summary(snapshot["events"], preferred_book=preferred_book)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
