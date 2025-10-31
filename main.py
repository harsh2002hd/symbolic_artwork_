from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Dict, List, Optional, Any
import httpx
import os
import json
from urllib.parse import quote_plus

# Import our art generator module
from art_generator import generate_artwork, get_art_settings

app = FastAPI(title="Symbolic Evolving Art API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response validation
class UserPersona(BaseModel):
    interests: Optional[List[str]] = []
    values: Optional[List[str]] = []
    personality_traits: Optional[List[str]] = []
    favorite_colors: Optional[List[str]] = []

class GenerateArtRequest(BaseModel):
    userPersona: Optional[UserPersona] = None
    frequency: Optional[str] = "5m"
    consistency: Optional[int] = 50
    serendipity: Optional[int] = 0

class ArtworkResponse(BaseModel):
    prompt: str
    timestamp: str
    settings: Dict[str, Any]

class GenerateArtResponse(BaseModel):
    success: bool
    artwork: Optional[ArtworkResponse] = None
    error: Optional[str] = None

class SettingsResponse(BaseModel):
    success: bool
    settings: Optional[Dict[str, Any]] = None
    error: Optional[str] = None

# API endpoint to generate new artwork
@app.post("/api/generate-art", response_model=GenerateArtResponse)
async def generate_art(request: GenerateArtRequest):
    try:
        # Convert Pydantic model to dict if persona exists
        user_persona_dict = request.userPersona.dict() if request.userPersona else {}
        
        # Handle optional parameters with default values
        frequency = request.frequency if request.frequency is not None else "5m"
        consistency = request.consistency if request.consistency is not None else 50
        serendipity = request.serendipity if request.serendipity is not None else 0
        
        artwork = await generate_artwork(
            user_persona_dict,
            frequency,
            consistency,
            serendipity
        )
        
        return GenerateArtResponse(
            success=True,
            artwork=ArtworkResponse(
                prompt=artwork["prompt"],
                timestamp=artwork["timestamp"],
                settings=artwork["settings"]
            )
        )
    except Exception as e:
        return GenerateArtResponse(
            success=False,
            error=f"Failed to generate artwork: {str(e)}"
        )

# API endpoint to get current settings
@app.get("/api/settings", response_model=SettingsResponse)
async def get_settings():
    try:
        settings = get_art_settings()
        return SettingsResponse(success=True, settings=settings)
    except Exception as e:
        return SettingsResponse(success=False, error=f"Failed to get settings: {str(e)}")

# Proxy endpoint to fetch image from Pollination AI
@app.get("/api/proxy-image")
async def proxy_image(prompt: str):
    if not prompt:
        raise HTTPException(status_code=400, detail="Prompt is required")
    
    try:
        # URL encode the prompt
        encoded_prompt = quote_plus(prompt)
        image_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"
        
        # Fetch the image using httpx
        async with httpx.AsyncClient() as client:
            response = await client.get(image_url)
            response.raise_for_status()
            
            # Return the image with appropriate headers
            return Response(
                content=response.content,
                headers={
                    "Content-Type": response.headers.get("content-type", "image/jpeg"),
                    "Cache-Control": "no-cache"
                }
            )
    except httpx.RequestError as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch image: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error proxying image: {str(e)}")

# Serve static files from the public directory (this should be last)
app.mount("/", StaticFiles(directory="public", html=True), name="public")