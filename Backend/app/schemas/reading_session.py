from pydantic import BaseModel
from typing import Dict

class ReadingSessionCreate(BaseModel):
    book_id: int
    duration_seconds: int
    date: str  

class ReadingSessionResponse(BaseModel):
    id: int
    user_id: int
    book_id: int
    date: str
    duration_seconds: int

    class Config:
        from_attributes = True
