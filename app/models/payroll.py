from pydantic import BaseModel
from datetime import date
from typing import Optional

class PayrollBase(BaseModel):
    employee_id: int
    salary_month: int  # Year only (e.g., 2025)
    month_number: int  # Month number (1-12)
    basic_salary: float
    allowances: float = 0.00
    deductions: float = 0.00
    payment_date: Optional[date] = None

class PayrollCreate(PayrollBase):
    pass

class PayrollUpdate(BaseModel):
    basic_salary: Optional[float] = None
    allowances: Optional[float] = None
    deductions: Optional[float] = None
    payment_date: Optional[date] = None

class PayrollResponse(PayrollBase):
    payroll_id: int
    net_salary: float

    class Config:
        from_attributes = True

class PayrollSummary(BaseModel):
    employee_id: int
    total_paid: float