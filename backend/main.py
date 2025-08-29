import os
from fastapi import FastAPI, Depends, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict

# --- Centralized Imports ---
from config.models import llm
from youtube_assistant import YouTubeAssistant
from resource_finder import find_external_resources

# --- Application Setup ---
app = FastAPI(title="YouTube AI Assistant", version="1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- In-Memory Cache for Assistants ---
assistants_cache: Dict[str, YouTubeAssistant] = {}

# --- Pydantic Models (with a common base) ---
class VideoRequest(BaseModel):
    video_id: str

class QARequest(VideoRequest): # QARequest now inherits from VideoRequest
    question: str

class SearchRequest(BaseModel):
    query: str

# --- Dependency for API Key Management ---
async def verify_api_key(x_api_key: str = Header(...)):
    if not x_api_key:
        raise HTTPException(status_code=400, detail="X-API-Key header is required.")
    os.environ["GOOGLE_API_KEY"] = x_api_key

# --- ✨ MODIFIED Dependency for Assistant Management ✨ ---
async def get_assistant(req: VideoRequest) -> YouTubeAssistant:
    """
    Dependency that gets or creates an assistant.
    It now directly depends on the request body having a `video_id`.
    """
    video_id = req.video_id
    if video_id in assistants_cache:
        print(f"✅ Returning cached assistant for video ID: {video_id}")
        return assistants_cache[video_id]
    
    print(f"🔧 Creating new assistant for video ID: {video_id}")
    assistant = YouTubeAssistant(video_id)
    if not assistant.is_ready:
        raise HTTPException(status_code=500, detail="Failed to initialize assistant. Transcript may not be available.")
    
    assistants_cache[video_id] = assistant
    return assistant

# --- API Endpoints (Now with a cleaner Depends call) ---

@app.post("/answer", dependencies=[Depends(verify_api_key)])
async def get_answer(req: QARequest, assistant: YouTubeAssistant = Depends(get_assistant)):
    answer = assistant.ask(req.question)
    return {"answer": answer}

@app.post("/summarize", dependencies=[Depends(verify_api_key)])
async def get_summary(req: VideoRequest, assistant: YouTubeAssistant = Depends(get_assistant)):
    summary = assistant.summarize()
    return {"summary": summary}

@app.post("/topics", dependencies=[Depends(verify_api_key)])
async def get_topics(req: VideoRequest, assistant: YouTubeAssistant = Depends(get_assistant)):
    topics = assistant.get_video_topics()
    return {"topics": topics}

@app.post("/search", dependencies=[Depends(verify_api_key)])
async def search_for_resources(req: SearchRequest):
    resources = find_external_resources(req.query, llm)
    return {"resources": resources}