from pydantic import BaseModel
from typing import Optional

class TeamStats(BaseModel):
    team: str
    efg: float
    tov: float
    orb: float
    ftr: float

class GameState(BaseModel):
    game_id: str
    home: str
    away: str
    home_score: int
    away_score: int
    minute: int
    neutral_site: bool = True
    venue_city: Optional[str] = None

class OddsSnapshot(BaseModel):
    game_id: str
    opener_spread_home: float
    live_spread_home: float

class TriggerResult(BaseModel):
    game_id: str
    trigger: str
    confidence: float
    recommendation: str
    reason: str
