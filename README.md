# Betting Triggers MVP

## Delivered phases
1. Scaffold: FastAPI + Next.js + docker-compose with Postgres/Redis
2. Data/engine: trigger evaluator endpoint + seed priors module
3. Dashboard: web page with trigger simulator
4. Hardening: `.env.example`, basic tests, startup script
5. Odds adapter + alerts: provider interface, DraftKings-preferred selection, background poller, Telegram alerts

## Start app
```bash
cd /home/pengo/.openclaw/workspace_main/GitHub/betting-triggers-mvp
cp .env.example .env   # first time only
chmod +x scripts/start.sh
./scripts/start.sh
```

## Links
- App: http://localhost:3000
- API docs: http://localhost:8000/docs
- Permanent deploy guide: `RAILWAY_DEPLOY.md`

## Recommended odds provider setup (The Odds API)
Website: **https://the-odds-api.com/**

1. Go to https://the-odds-api.com/ and create an account.
2. Copy your API key from dashboard.
3. Update `.env`:
```bash
ODDS_PROVIDER=theoddsapi
ODDS_API_KEY=your_real_key
ODDS_SPORT_KEY=basketball_ncaab
ODDS_REGIONS=us
ODDS_MARKETS=h2h,spreads,totals
PREFERRED_BOOK=draftkings
POLL_SECONDS=20
ALERT_MIN_MOVE=1.5
```
4. Restart services:
```bash
docker compose down
docker compose up -d
```
5. Validate:
- `GET /config` → key/provider status (`has_api_key: true`)
- `GET /odds/fetch` → normalized provider odds
- `GET /odds/preferred` → DraftKings-preferred selection (fallback if unavailable)
- `GET /odds/live-summary` → simplified game list for app selector

## Telegram alert setup
1. Create a bot with **@BotFather** on Telegram (`/newbot`) and copy bot token.
2. Get your chat id (for your DM, your id is `7081502550`).
3. Put bot credentials in `.env`:
```bash
TELEGRAM_BOT_TOKEN=123456:ABCDEF...
TELEGRAM_CHAT_ID=7081502550
```
4. Restart `api` + `poller`:
```bash
docker compose restart api poller
```
5. Send test alert:
```bash
curl -X POST http://localhost:8000/alerts/test
```

## Poller behavior
- Polls odds every `POLL_SECONDS`
- Stores first-seen home spread as opener (`OPENER_CACHE_PATH`)
- Sends Telegram alert when spread move magnitude exceeds `ALERT_MIN_MOVE`
- Uses preferred book `draftkings` when available; otherwise falls back

## Run tests
```bash
cd backend
pip install -r requirements.txt
pytest -q
```
