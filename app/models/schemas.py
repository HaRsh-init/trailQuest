from pydantic import BaseModel

class Trail(BaseModel):
    id: str
    name: str
    region: str
    difficulty: str
    duration_days: int
    altitude_m: int
    description: str

class OffbeatPlace(BaseModel):
    id: str
    name: str
    region: str
    description: str
    how_to_reach: str
    crowd_level: str

class SuggestRequest(BaseModel):
    mood: str
    duration_days: int = None
    difficulty: str = None
    region: str = None