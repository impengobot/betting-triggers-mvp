# Deploy to Railway (Permanent Share Link)

This app should be deployed as **3 Railway services** from the same GitHub repo:

1. `bt-api` (backend API)
2. `bt-poller` (background alert worker)
3. `bt-web` (Next.js UI)

---

## 0) Push repo to GitHub

From local:

```bash
cd /home/pengo/.openclaw/workspace_main/GitHub/betting-triggers-mvp
git remote add origin https://github.com/<your-user>/<your-repo>.git
git branch -M main
git push -u origin main
```

---

## 1) Create Railway project

- Go to: https://railway.app/
- New Project → **Deploy from GitHub repo**
- Select your repo

---

## 2) Create API service (`bt-api`)

- New Service → GitHub Repo (same repo)
- **Root Directory:** `backend`
- Railway should detect Dockerfile automatically
- Expose public domain (Generate Domain)

Set env vars on `bt-api`:

```bash
ODDS_PROVIDER=theoddsapi
ODDS_API_KEY=YOUR_ODDS_API_KEY
ODDS_SPORT_KEY=basketball_ncaab
ODDS_REGIONS=us
ODDS_MARKETS=h2h,spreads,totals
PREFERRED_BOOK=draftkings
POLL_SECONDS=20
ALERT_MIN_MOVE=1.5
OPENER_CACHE_PATH=/tmp/opener_cache.json
TELEGRAM_BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
TELEGRAM_CHAT_ID=7081502550
ALERT_HISTORY_PATH=/tmp/alerts_history.json
```

---

## 3) Create Poller service (`bt-poller`)

- New Service → GitHub Repo (same repo)
- **Root Directory:** `backend`
- Start command override:

```bash
python -m app.poller
```

Use same env vars as `bt-api` (copy/paste).

---

## 4) Create Web service (`bt-web`)

- New Service → GitHub Repo (same repo)
- **Root Directory:** `frontend`
- Dockerfile auto-detected
- Generate domain (this is your permanent buddy link)

Set env var on `bt-web`:

```bash
NEXT_PUBLIC_API_BASE=https://<bt-api-domain>
```

Then redeploy `bt-web`.

---

## 5) Verify

- `https://<bt-api-domain>/config` shows `has_api_key: true`
- `https://<bt-api-domain>/odds/live-summary` returns games
- In `bt-api`, run test endpoint:
  - `POST /alerts/test` (from docs)
- Open `https://<bt-web-domain>` on phone

That web domain is your **permanent share link**.
