from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date
from enum import Enum

class EmployeeStatus(str, Enum):
    active = "Active"
    inactive = "Inactive"

class EmployeeBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone_number: Optional[str] = None
    hire_date: date
    job_title: str
    department_id: Optional[int] = None
    salary: Optional[float] = None
    manager_id: Optional[int] = None
    status: EmployeeStatus = EmployeeStatus.active

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone_number: Optional[str] = None
    job_title: Optional[str] = None
    department_id: Optional[int] = None
    salary: Optional[float] = None
    manager_id: Optional[int] = None
    status: Optional[EmployeeStatus] = None

class EmployeeInDB(EmployeeBase):
    employee_id: int

    class Config:
        from_attributes = True

class EmployeeResponse(EmployeeInDB):
    pass

class EmployeeSummary(BaseModel):
    employee_id: int
    first_name: str
    last_name: str
    email: EmailStr
    job_title: str