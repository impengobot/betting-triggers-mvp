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

## Recommended odds provider setup (The Odds API)
1. Create account and get API key.
2. Update `.env`:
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
3. Restart services:
```bash
docker compose down
docker compose up -d
```
4. Validate:
- `GET /config` → key/provider status
- `GET /odds/fetch` → normalized provider odds
- `GET /odds/preferred` → DraftKings-preferred selection (fallback if unavailable)

## Telegram alert setup
1. Put bot credentials in `.env`:
```bash
TELEGRAM_BOT_TOKEN=123456:ABCDEF...
TELEGRAM_CHAT_ID=7081502550
```
2. Restart `api` + `poller`:
```bash
docker compose restart api poller
```
3. Send test alert:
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
