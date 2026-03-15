import json
import os
import time
import httpx

ALERT_HISTORY_PATH = os.getenv("ALERT_HISTORY_PATH", "/tmp/alerts_history.json")


def _append_history(item: dict) -> None:
    history = []
    if os.path.exists(ALERT_HISTORY_PATH):
        try:
            with open(ALERT_HISTORY_PATH, "r", encoding="utf-8") as f:
                history = json.load(f)
        except Exception:
            history = []

    history.append(item)
    history = history[-200:]
    with open(ALERT_HISTORY_PATH, "w", encoding="utf-8") as f:
        json.dump(history, f)


def get_alert_history() -> list[dict]:
    if not os.path.exists(ALERT_HISTORY_PATH):
        return []
    try:
        with open(ALERT_HISTORY_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def send_telegram_alert(text: str) -> bool:
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "").strip()

    event = {
        "ts": int(time.time()),
        "text": text,
        "channel": "telegram",
        "sent": False,
    }

    if not token or not chat_id:
        _append_history(event)
        return False

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {"chat_id": chat_id, "text": text}
    try:
        with httpx.Client(timeout=15) as client:
            r = client.post(url, json=payload)
            r.raise_for_status()
        event["sent"] = True
        _append_history(event)
        return True
    except Exception:
        _append_history(event)
        return False
