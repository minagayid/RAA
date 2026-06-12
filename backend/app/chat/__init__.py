from typing import Dict
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()
class ChatRequest(BaseModel):
    message: str
    model: str

class ChatResponse(BaseModel):
    response: str
    model: str

@router.post("/send", response_model=ChatResponse)
async def send_chat(request: ChatRequest):
    processed = request.message[::-1]
    return ChatResponse(response=processed, model=request.model)
