from fastapi import APIRouter, HTTPException, status, Depends, Header
from typing import Optional
from app.db import get_connection
from app.models.payroll import PayrollSummary, PayrollResponse, PayrollUpdate, PayrollCreate
from app.models.employee import EmployeeSummary, EmployeeResponse, EmployeeInDB, EmployeeUpdate, EmployeeCreate
from datetime import datetime
from typing import List
from passlib.context import CryptContext
import mysql.connector
from app.Token.verify_api import verify_token

router = APIRouter(prefix="/payroll", tags=["payroll"], dependencies=[Depends(verify_token)],  # Applies to all endpoints
    responses={401: {"description": "Unauthorized"}})

@router.get("/", response_model=List[PayrollResponse])
async def get_all_payrolls():
    """Get all payroll records"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM payroll")
        payrolls = cursor.fetchall()
        return payrolls
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.get("/employee/{employee_id}", response_model=List[PayrollResponse])
async def get_employee_payroll(employee_id: int):
    """Get payroll records for a specific employee"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM payroll WHERE employee_id = %s", (employee_id,))
        payrolls = cursor.fetchall()
        
        if not payrolls:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No payroll records found for this employee"
            )
            
        return payrolls
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.post("/", response_model=PayrollResponse, status_code=status.HTTP_201_CREATED)
async def create_payroll(payroll: PayrollCreate):
    """Create a new payroll record"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        # Check if payroll already exists for this employee and month
        cursor.execute("""
            SELECT * FROM payroll 
            WHERE employee_id = %s AND salary_month = %s AND month_number = %s
        """, (payroll.employee_id, payroll.salary_month, payroll.month_number))
        
        if cursor.fetchone():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Payroll already exists for this employee and month"
            )
        
        cursor.execute("""
            INSERT INTO payroll (
                employee_id, salary_month, month_number,
                basic_salary, allowances, deductions, payment_date
            ) VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            payroll.employee_id,
            payroll.salary_month,
            payroll.month_number,
            payroll.basic_salary,
            payroll.allowances,
            payroll.deductions,
            payroll.payment_date
        ))
        connection.commit()
        
        payroll_id = cursor.lastrowid
        cursor.execute("SELECT * FROM payroll WHERE payroll_id = %s", (payroll_id,))
        new_payroll = cursor.fetchone()
        return new_payroll
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.put("/{payroll_id}", response_model=PayrollResponse)
async def update_payroll(payroll_id: int, payroll: PayrollUpdate):
    """Update a payroll record"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        # Check if payroll exists
        cursor.execute("SELECT * FROM payroll WHERE payroll_id = %s", (payroll_id,))
        if not cursor.fetchone():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Payroll record not found"
            )
        
        # Build dynamic update query
        update_fields = []
        params = []
        
        if payroll.basic_salary is not None:
            update_fields.append("basic_salary = %s")
            params.append(payroll.basic_salary)
        if payroll.allowances is not None:
            update_fields.append("allowances = %s")
            params.append(payroll.allowances)
        if payroll.deductions is not None:
            update_fields.append("deductions = %s")
            params.append(payroll.deductions)
        if payroll.payment_date is not None:
            update_fields.append("payment_date = %s")
            params.append(payroll.payment_date)
            
        if not update_fields:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No fields to update"
            )
            
        query = f"UPDATE payroll SET {', '.join(update_fields)} WHERE payroll_id = %s"
        params.append(payroll_id)
        
        cursor.execute(query, tuple(params))
        connection.commit()
        
        # Return updated payroll
        cursor.execute("SELECT * FROM payroll WHERE payroll_id = %s", (payroll_id,))
        updated_payroll = cursor.fetchone()
        return updated_payroll
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.delete("/{payroll_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_payroll(payroll_id: int):
    """Delete a payroll record"""
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        cursor.execute("DELETE FROM payroll WHERE payroll_id = %s", (payroll_id,))
        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Payroll record not found"
            )
        connection.commit()
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.get("/summary", response_model=List[PayrollSummary])
async def get_payroll_summary():
    """Get payroll summary report"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            SELECT employee_id, SUM(net_salary) AS total_paid
            FROM payroll
            GROUP BY employee_id
        """)
        summary = cursor.fetchall()
        return summary
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()