# Betting Triggers MVP

## Delivered phases
1. Scaffold: FastAPI + Next.js + docker-compose with Postgres/Redis
2. Data/engine: trigger evaluator endpoint + seed priors module
3. Dashboard: web page with health + sample games + priors + trigger simulator
4. Hardening: `.env.example`, basic tests, startup script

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

## Odds provider (DraftKings-preferred)
This app uses a provider adapter and selects DraftKings (`PREFERRED_BOOK=draftkings`) whenever that book is present.

### Recommended provider
Use **The Odds API** (includes DraftKings book data in supported regions/markets).

### Setup steps
1. Create provider account and get API key.
2. Edit `.env`:
```bash
ODDS_PROVIDER=theoddsapi
ODDS_API_KEY=your_real_key
ODDS_SPORT_KEY=basketball_ncaab
ODDS_REGIONS=us
ODDS_MARKETS=h2h,spreads,totals
PREFERRED_BOOK=draftkings
```
3. Restart services:
```bash
docker compose down
docker compose up -d
```
4. Test endpoints:
- `GET /config` (verify key loaded)
- `GET /odds/fetch` (raw normalized events)
- `GET /odds/preferred` (DraftKings-preferred selection per game)

If DraftKings is unavailable for a specific game, fallback is first available book.

## Run tests
```bash
cd backend
pip install -r requirements.txt
pytest -q
```
