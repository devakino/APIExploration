from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel
import uuid

app = FastAPI()

# In-memory store for API keys
api_keys = {}

# Request model to create a new key
class KeyRequest(BaseModel):
    username: str  # simulate different users

# Endpoint to generate a new API key
@app.post("/generate-key")
def generate_key(req: KeyRequest):
    new_key = str(uuid.uuid4())
    api_keys[new_key] = req.username  # store username with key (optional)
    return {"api_key": new_key, "user": req.username}

# Protected endpoint: requires valid API key
@app.get("/read-data")
def read_data(request: Request):
    api_key = request.headers.get("x-api-key")
    
    if not api_key:
        raise HTTPException(status_code=401, detail="API key is missing")
    
    if api_key not in api_keys:
        raise HTTPException(status_code=403, detail="Invalid API key")
    
    return {
        "message": "Welcome!",
        "data": "Here is your protected data.",
        "user": api_keys[api_key]
    }
