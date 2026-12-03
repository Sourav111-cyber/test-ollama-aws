import os
import httpx
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Ollama API")

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
DEFAULT_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")



class PromptRequest(BaseModel):
    prompt: str
    model: str = DEFAULT_MODEL


@app.get("/")
def home():
    return{
        "message": "Ollama API is running",
        "endpoints": {
            "health": "/health",
            "models": "/models",
            "generate": "/generate",
        }
    }

@app.get("/health")
async def health():
    try:
        async with httpx.AsyncClient() as Client:
            response = await Client.get(f"{OLLAMA_BASE_URL}/api/tags")

        return {
            "status": "healthy",
            "models": response.json()["models"]
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e)
        }

@app.get("/models")
async def models():
        async with httpx.AsyncClient() as Client:
            response = await Client.get(f"{OLLAMA_BASE_URL}/api/tags")
        return response.json()

@app.post("/generate")
async def generate(prompt_request: PromptRequest):
    payload = {
        "model": prompt_request.model,
        "prompt": prompt_request.prompt,
        "stream": False
    }

    async with httpx.AsyncClient(timeout=120) as Client:
        response = await Client.post(
            f"{OLLAMA_BASE_URL}/api/generate", 
            json=payload
        )

        
    return response.json()