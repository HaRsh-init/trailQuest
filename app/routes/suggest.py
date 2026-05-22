from fastapi import APIRouter, HTTPException
from app.models.schemas import SuggestRequest
from app.routes.trails import get_trail
from app.services.ai_services import get_trail_suggestion

suggest_router = APIRouter()

@suggest_router.post("/suggest")
def suggest_trail(request: SuggestRequest):
    trail_id = get_trail_suggestion(request)
    trail = get_trail(trail_id)
    if not trail:
        raise HTTPException(status_code=404, detail="AI suggested an unknown trail")
    return trail