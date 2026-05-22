from fastapi import APIRouter, HTTPException
from app.services.data_services import get_all_trails
from app.models.schemas import Trail
from app.services.ai_services import get_trail_narrative

router = APIRouter()

@router.get("/trails")
def get_trails(difficulty: str= None, region: str= None) -> list[Trail]:
    trails = get_all_trails()
    if difficulty:
        trails = [trail for trail in trails if trail.difficulty == difficulty]
    if region:
        trails = [trail for trail in trails if trail.region == region]
    return trails

@router.get("/trails/{trail_id}")
def get_trail(trail_id: str) -> Trail:
    trails = get_all_trails()
    trail = next((t for t in trails if t.id == trail_id), None)
    if not trail:
        raise HTTPException(status_code=404, detail="Trail not found")
    return trail

@router.get("/trails/{trail_id}/narrative")
def get_trail_narrative_endpoint(trail_id: str) -> str:
    trails = get_all_trails()
    trail = next((t for t in trails if t.id == trail_id), None)
    if not trail:
        raise HTTPException(status_code=404, detail="Trail not found")
    narrative = get_trail_narrative(trail)
    return narrative