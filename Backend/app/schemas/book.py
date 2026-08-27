from pydantic import BaseModel, field_validator
from typing import Optional

class BookAdd(BaseModel):
    title: str
    authors: list[str]
    cover: str
    year: Optional[int] = None
    key: str
    total_pages: Optional[int] = None
    ebook_access: Optional[str] = None
    has_fulltext: bool = False
    genre: Optional[str] = None
    notes: Optional[str] = None

class BookUpdate(BaseModel):
    title: Optional[str] = None
    authors: Optional[list[str]] = None
    cover: Optional[str] = None
    year: Optional[int] = None
    key: Optional[str] = None
    total_pages: Optional[int] = None
    ebook_access: Optional[str] = None
    has_fulltext: Optional[bool] = None
    status: Optional[str] = None
    rating: Optional[float] = None
    pages_read: Optional[int] = None
    date_started: Optional[str] = None
    date_finished: Optional[str] = None
    genre: Optional[str] = None
    notes: Optional[str] = None


class BookResponse(BaseModel):
    id: int
    title: str
    authors: list[str]
    cover: str
    year: Optional[int]
    key: str
    status: str
    rating: float
    pages_read: int
    total_pages: Optional[int]
    date_started: Optional[str]
    date_finished: Optional[str]
    genre: Optional[str] = None
    notes: Optional[str] = None
    has_pdf: bool = False
    pdf_filename: Optional[str] = None

    @field_validator("authors", mode="before")
    @classmethod
    def split_authors(cls, v):
        if isinstance(v, str):
            return v.split(",")
        return v

    @classmethod
    def compute_has_pdf(cls, v, info):
        return v

    class Config:
        from_attributes = True