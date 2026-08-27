from app.schemas.ai import TextSimplificationRequest, TextSimplificationResponse
from app.services.ai_service import AIService
from fastapi import HTTPException

async def simplify_text(data: TextSimplificationRequest) -> TextSimplificationResponse:
    if not data.text or not data.text.strip():
        raise HTTPException(status_code=400, detail="Selected text cannot be empty.")
    
    return await AIService.simplify_text(data)
