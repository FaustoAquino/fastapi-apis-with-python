from pydantic import BaseModel, Field
from typing import Optional

class Player(BaseModel):
    id: Optional[int] = None
    name: str = Field(min_length=3, max_length=50)
    team: str = Field(min_length=3, max_length=50)
    position: str = Field(
        pattern="^(Goalkeeper|Defender|Midfielder|Forward)$",
        description="Allowed values: Goalkeeper, Defender, Midfielder, or Forward")
    age: int = Field(
        ge=15, 
        le=50,
        description="The player's age must be between 15 and 50 years old"
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "id": 1,
                "name": "Cristiano Ronaldo",
                "team": "Al-Nassr",
                "position": "Forward",
                "age": 39
            }
        }
    }