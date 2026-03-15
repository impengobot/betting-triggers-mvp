from fastapi import APIRouter
from .models import TeamStats, GameState, OddsSnapshot
from .engine import evaluate
from .priors import SEED_PRIORS

router = APIRouter()


@router.get("/health")
def health():
    return {"ok": True}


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
