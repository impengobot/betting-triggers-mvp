from fastapi import FastAPI
from .routes import router

app = FastAPI(title="Betting Triggers MVP", version="0.1.0")
app.include_router(router)
