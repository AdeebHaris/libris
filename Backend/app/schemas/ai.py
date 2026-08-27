from pydantic import BaseModel
from typing import Optional, List

class VocabularyItem(BaseModel):
    word: str
    definition: str
    simple_synonym: str

class TextSimplificationRequest(BaseModel):
    text: str
    book_title: Optional[str] = None
    mode: Optional[str] = "simplify"


class TextSimplificationResponse(BaseModel):
    original_text: str
    simplified_text: str
    summary: str
    key_vocabulary: List[VocabularyItem] = []