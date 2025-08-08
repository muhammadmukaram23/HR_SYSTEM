from pydantic import BaseModel
from datetime import date
from enum import Enum
from typing import Optional

class LeaveType(str, Enum):
    sick = "Sick Leave"
    casual = "Casual Leave"
    annual = "Annual Leave"
    maternity = "Maternity Leave"

class LeaveStatus(str, Enum):
    pending = "Pending"
    approved = "Approved"
    rejected = "Rejected"

class LeaveBase(BaseModel):
    employee_id: int
    leave_type: LeaveType
    start_date: date
    end_date: date
    reason: Optional[str] = None
    status: LeaveStatus = LeaveStatus.pending

class LeaveCreate(LeaveBase):
    pass

class LeaveUpdate(BaseModel):
    leave_type: Optional[LeaveType] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    reason: Optional[str] = None

class LeaveResponse(LeaveBase):
    leave_id: int

    class Config:
        from_attributes = True