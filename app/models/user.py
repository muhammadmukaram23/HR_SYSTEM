from pydantic import BaseModel, EmailStr
from enum import Enum
from typing import Optional

class UserRole(str, Enum):
    admin = "Admin"
    hr = "HR"
    employee = "Employee"

class UserBase(BaseModel):
    username: str
    role: UserRole
    employee_id: Optional[int] = None

class UserCreate(UserBase):
    password: str  # This will be hashed before storage

class UserUpdate(BaseModel):
    username: Optional[str] = None
    password: Optional[str] = None
    role: Optional[UserRole] = None
    employee_id: Optional[int] = None

class UserInDB(UserBase):
    user_id: int
    password_hash: str  # Never returned in responses

    class Config:
        from_attributes = True

class UserResponse(UserBase):
    user_id: int

