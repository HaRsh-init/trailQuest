#import google.generativeai as genai
from groq import Groq
import os
from app.models.schemas import Trail, SuggestRequest
from app.services.data_services import get_all_trails


def get_trail_narrative(trail: Trail) -> str:
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    
    prompt = f"Write a vivid 2 paragraph description of this trail for a hiker: {trail.name} in {trail.region}, altitude {trail.altitude_m}m, difficulty {trail.difficulty}. Description: {trail.description}"
    
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ],
        max_tokens=500
    )
    
    return response.choices[0].message.content

def get_trail_suggestion(request: SuggestRequest) -> str:
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    
    # Load all trails and format them for the prompt
    trails = get_all_trails()
    trails_text = "\n".join([
        f"- ID: {t.id}, Name: {t.name}, Region: {t.region}, Difficulty: {t.difficulty}, Duration: {t.duration_days} days"
        for t in trails
    ])
    
    prompt = f"""You are a hiking expert for India. A user wants a trail recommendation.

User preferences:
- Mood: {request.mood}
- Available days: {request.duration_days}
- Difficulty: {request.difficulty}
- Region: {request.region}

Available trails:
{trails_text}

Reply with ONLY the trail ID that best matches. Nothing else. Just the ID."""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=50
    )
    
    trail_id = response.choices[0].message.content.strip()
    return trail_id
