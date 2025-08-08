from pydantic import BaseModel
from typing import Optional

class DepartmentBase(BaseModel):
    department_name: str
    location: Optional[str] = None

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentUpdate(BaseModel):
    department_name: Optional[str] = None
    location: Optional[str] = None

class DepartmentInDB(DepartmentBase):
    department_id: int

    class Config:
        from_attributes = True

class DepartmentResponse(DepartmentInDB):
    pass

class DepartmentSummary(BaseModel):
    department_id: int
    department_name: str