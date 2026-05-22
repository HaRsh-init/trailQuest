from fastapi import APIRouter, HTTPException
from app.services.data_services import get_alloffbeat
from app.models.schemas import OffbeatPlace

offbeat_router = APIRouter()

@offbeat_router.get("/offbeat")
def get_offbeat_places(region: str= None, crowd_level: str= None) -> list[OffbeatPlace]:
    places = get_alloffbeat()
    if region:
        places = [place for place in places if place.region == region]
    if crowd_level:
        places = [place for place in places if place.crowd_level == crowd_level]
    return places

@offbeat_router.get("/offbeat/{place_id}")
def get_offbeat_place(place_id: str) -> OffbeatPlace:
    places = get_alloffbeat()
    place = next((p for p in places if p.id == place_id), None)
    if not place:
        raise HTTPException(status_code=404, detail="Offbeat place not found")
    return place

