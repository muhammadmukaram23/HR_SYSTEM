from pydantic import BaseModel
from datetime import date, time
from typing import Optional
from enum import Enum
from pydantic import BaseModel, field_validator
from datetime import time, timedelta
from typing import Optional, Union

class AttendanceStatus(str, Enum):
    present = "Present"
    absent = "Absent"
    leave = "Leave"

class AttendanceBase(BaseModel):
    employee_id: int
    attendance_date: date
    check_in: Optional[time] = None
    check_out: Optional[time] = None
    status: AttendanceStatus = AttendanceStatus.present
    remarks: Optional[str] = None

class AttendanceCreate(AttendanceBase):
    pass

class AttendanceUpdate(BaseModel):
    check_in: Optional[time] = None
    check_out: Optional[time] = None
    status: Optional[AttendanceStatus] = None
    remarks: Optional[str] = None

class AttendanceInDB(AttendanceBase):
    attendance_id: int

    class Config:
        from_attributes = True

class AttendanceResponse(BaseModel):
    attendance_id: int
    employee_id: int
    attendance_date: date
    check_in: Optional[time] = None
    check_out: Optional[time] = None
    status: AttendanceStatus
    remarks: Optional[str] = None

    @field_validator('check_in', 'check_out', mode='before')
    def convert_timedelta_to_time(cls, v):
        if isinstance(v, timedelta):
            # Convert timedelta to time object
            total_seconds = int(v.total_seconds())
            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60
            seconds = total_seconds % 60
            return time(hour=hours, minute=minutes, second=seconds)
        return v
class CompanyAttendanceReport(BaseModel):
    employee_id: int
    total_days: int
    present_days: int
    absent_days: int
    leave_days: int
    attendance_rate: float

    @classmethod
    def calculate_rate(cls, present_days: int, total_days: int) -> float:
        return round((present_days / total_days) * 100, 2) if total_days > 0 else 0.0