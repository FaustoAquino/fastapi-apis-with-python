from fastapi import FastAPI
from app.routers.players import router as player_router

app = FastAPI()
app.title = "Football Players API"

app.include_router(player_router)