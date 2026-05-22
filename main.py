from fastapi import FastAPI
from app.models.schemas import Trail
from app.routes.trails import router
from app.routes.offbeat import offbeat_router
from app.routes.suggest import suggest_router
from dotenv import load_dotenv
import os

load_dotenv()

os.environ.get("GROQ_API_KEY")

app= FastAPI(
    title= "Trail Quest",
    description= "Find mountain trails and offbeat places across India",
    version= "1.0.0"
)

app.include_router(router)
app.include_router(offbeat_router)
app.include_router(suggest_router)