from pydantic import BaseModel, Field
from typing import Optional

class UserSignup(BaseModel):
    name:str
    email:str
    password:str = Field(max_length=15)

class UserLogin(BaseModel):
    name: str
    password: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    yearly_goal: Optional[int] = None

class UserResponse(BaseModel):
    name:str
    email:str
    yearly_goal:int | None = None

    class Config:
        from_attributes = True