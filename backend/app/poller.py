import json
import os
import time
from datetime import datetime, timezone

from .odds_service import fetch_odds, preferred_snapshot
from .odds_utils import extract_home_spread
from .alerting import send_telegram_alert

CACHE_PATH = os.getenv("OPENER_CACHE_PATH", "/tmp/opener_cache.json")
ALERT_MIN_MOVE = float(os.getenv("ALERT_MIN_MOVE", "1.5"))
POLL_SECONDS = int(os.getenv("POLL_SECONDS", "20"))


def _load_cache() -> dict:
    if not os.path.exists(CACHE_PATH):
        return {}
    try:
        with open(CACHE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def _save_cache(data: dict) -> None:
    with open(CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f)


def _build_alert(game: dict, opener: float, live: float) -> str:
    move = live - opener
    direction = "toward home" if move < 0 else "toward away"
    return (
        f"📈 Betting Trigger\n"
        f"Game: {game.get('away_team')} @ {game.get('home_team')}\n"
        f"Book: {(game.get('selected_book') or {}).get('book', 'unknown')}\n"
        f"Home spread opener: {opener:+.1f}\n"
        f"Home spread live: {live:+.1f}\n"
        f"Move: {move:+.1f} ({direction})\n"
        f"Time: {datetime.now(timezone.utc).isoformat()}"
    )


def run_forever() -> None:
    print(f"poller started: every {POLL_SECONDS}s, min_move={ALERT_MIN_MOVE}")
    cache = _load_cache()

    while True:
        try:
            snapshot = fetch_odds()
            preferred = preferred_snapshot(snapshot["events"])
            changed = False

            for game in preferred["games"]:
                gid = game.get("game_id")
                home = game.get("home_team")
                selected_book = game.get("selected_book")
                live_home_spread = extract_home_spread(selected_book, home)
                if gid is None or live_home_spread is None:
                    continue

                prev = cache.get(gid)
                if prev is None:
                    cache[gid] = {
                        "opener_home_spread": live_home_spread,
                        "last_alerted_move": 0.0,
                    }
                    changed = True
                    continue

                opener = float(prev.get("opener_home_spread", live_home_spread))
                move = live_home_spread - opener
                last_alerted = float(prev.get("last_alerted_move", 0.0))

                if abs(move) >= ALERT_MIN_MOVE and abs(move - last_alerted) >= 0.5:
                    msg = _build_alert(game, opener, live_home_spread)
                    sent = send_telegram_alert(msg)
                    print(f"alert {'sent' if sent else 'skipped'} for {gid}: move={move:+.1f}")
                    prev["last_alerted_move"] = move
                    cache[gid] = prev
                    changed = True

            if changed:
                _save_cache(cache)

        except Exception as e:
            print(f"poller error: {e}")

        time.sleep(POLL_SECONDS)


if __name__ == "__main__":
    run_forever()
