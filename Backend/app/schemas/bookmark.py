from pydantic import BaseModel, Field
from typing import Optional

class BookmarkCreate(BaseModel):
    page_number: int = Field(...,ge=1, description="Page number being bookmarked")
    note: Optional[str] = Field(None, description="Optional custom user note")
    snippet: Optional[str] = Field(None, description="Optional text preview from page")


class BookmarkUpdate(BaseModel):
    note: Optional[str] = Field(None, description="Update custom note")

class BookmarkResponse(BaseModel):
    id: int
    book_id: int
    page_number: int
    note: Optional[str] = None
    snippet: Optional[str] = None
    created_at: str

    class Config:
        from_attributes = True