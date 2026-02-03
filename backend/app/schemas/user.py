from typing import Optional
from datetime import datetime
from pydantic import BaseModel

class UserBase(BaseModel):
    username: Optional[str] = None
    is_active: Optional[bool] = True
    is_superuser: bool = False
    traffic_limit: Optional[int] = 0
    expire_date: Optional[datetime] = None

class UserCreate(UserBase):
    username: str
    password: str

class UserUpdate(UserBase):
    password: Optional[str] = None

class UserInDBBase(UserBase):
    id: int
    created_at: Optional[datetime]
    used_traffic: int

    class Config:
        orm_mode = True

class User(UserInDBBase):
    pass
