from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str

class UserLogin(BaseModel):
    username: str
    password: str

class announcementCreate(BaseModel):
    title: str
    content: str

class announcementOut(BaseModel):
    id: int
    title: str
    content: str
    created_at: datetime

    model_config = ConfigDict(from_attributes = True)

# Schema for lost and found
# For creating lost and found entry
class LostFoundCreate(BaseModel):
    title: str
    image_url: Optional[str] = None
    description: str
    is_found: bool

# For getting lost and found entry
class LostFoundOut(BaseModel):
    id: int
    title: str
    image_url: Optional[str] = None
    description: str
    is_found: bool
    created_by: str
    created_at: datetime

    model_config = ConfigDict(from_attributes = True)


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
