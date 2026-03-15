# Betting Triggers MVP

## Delivered phases
1. Scaffold: FastAPI + Next.js + docker-compose with Postgres/Redis
2. Data/engine: trigger evaluator endpoint + seed priors module
3. Dashboard: web page with health + sample games + priors
4. Hardening: `.env.example`, basic tests, startup script

## Start app
```bash
cd /home/pengo/.openclaw/workspace_main/GitHub/betting-triggers-mvp
chmod +x scripts/start.sh
./scripts/start.sh
```

## Links
- App: http://localhost:3000
- API docs: http://localhost:8000/docs

## Run tests
```bash
cd backend
pip install -r requirements.txt
pytest -q
```
