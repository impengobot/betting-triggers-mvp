from .models import GameState, OddsSnapshot, TeamStats, TriggerResult


def evaluate(game: GameState, odds: OddsSnapshot, home_stats: TeamStats, away_stats: TeamStats) -> TriggerResult:
    margin = game.home_score - game.away_score
    line_move = odds.live_spread_home - odds.opener_spread_home
    home_strength = home_stats.efg - home_stats.tov + home_stats.orb + home_stats.ftr
    away_strength = away_stats.efg - away_stats.tov + away_stats.orb + away_stats.ftr
    edge = home_strength - away_strength

    if margin < 0 and line_move > 1.5 and edge > 0:
        return TriggerResult(
            game_id=game.game_id,
            trigger="buy-home-live",
            confidence=0.71,
            recommendation=f"Bet {game.home} live spread/ML",
            reason="Trailing + line drift + positive model edge",
        )

    if margin > 6 and line_move < -2:
        return TriggerResult(
            game_id=game.game_id,
            trigger="fade-home",
            confidence=0.64,
            recommendation=f"Bet {game.away} live +pts",
            reason="Inflated favorite beyond opener baseline",
        )

    return TriggerResult(
        game_id=game.game_id,
        trigger="pass",
        confidence=0.55,
        recommendation="No bet",
        reason="No high-conviction trigger met",
    )
