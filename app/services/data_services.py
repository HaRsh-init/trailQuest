from pathlib import Path
import json
from app.models.schemas import Trail, OffbeatPlace

def get_all_trails():
    trails_file = Path(__file__).parent.parent / "data" / "trails.json"
    with open(trails_file, "r") as f:
        trails_data = json.load(f)
    return [Trail(**trail) for trail in trails_data]

def get_alloffbeat():
    places_file = Path(__file__).parent.parent / "data" / "offbeat_places.json"
    with open(places_file, "r") as f:
        places_data = json.load(f)
    return [OffbeatPlace(**place) for place in places_data]