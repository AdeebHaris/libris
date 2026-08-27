from fastapi import APIRouter, Depends
from app.schemas.ai import TextSimplificationRequest, TextSimplificationResponse
from app.controllers import ai_controller
from app.middleware.auth_middleware import get_current_user

router = APIRouter()

@router.post("/simplify", response_model=TextSimplificationResponse, dependencies=[Depends(get_current_user)])
async def simplify_selected_text(data: TextSimplificationRequest):
    return await ai_controller.simplify_text(data)
