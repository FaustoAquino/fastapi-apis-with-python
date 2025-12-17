from fastapi import APIRouter, Path, status
from fastapi.responses import JSONResponse
from app.models.players import players
from app.schemas.players import Player
from typing import List

router = APIRouter(prefix="/players", tags=["Players"])

@router.get("/", response_model=List[Player], status_code=200)
def get_players():
    return JSONResponse(content=players, status_code=200)

@router.get("/{id}", response_model=Player)
def get_player(id: int = Path(ge=1)):
    for p in players:
        if p["id"] == id:
            return JSONResponse(content=p, status_code=200)
    return JSONResponse(status_code=404, content={"message": "Player not found"})

@router.post("/", response_model=List[Player], status_code=status.HTTP_201_CREATED)
def create_player(player: Player):
    players.append(player.model_dump())
    return JSONResponse(content=players, status_code=201)