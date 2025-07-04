from pydantic import BaseModel, EmailStr
from datetime import datetime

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

    class Config:
        orm_mode = True

# Schema for lost and found
# For creating lost and found entry
class LostFoundCreate(BaseModel):
    title: str
    description: str
    is_found: bool

# For getting lost and found entry
class LostFoundOut(BaseModel):
    id: int
    title: str
    description: str
    is_found: bool
    created_by: str
    created_at: datetime

    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
