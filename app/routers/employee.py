from fastapi import APIRouter, HTTPException, status, Depends, Header
from typing import Optional
from app.db import get_connection
from app.models.employee import EmployeeSummary, EmployeeResponse, EmployeeInDB, EmployeeUpdate, EmployeeCreate
from app.models.departments import DepartmentSummary,DepartmentResponse,DepartmentInDB,DepartmentUpdate,DepartmentCreate
from datetime import datetime
from typing import List
from passlib.context import CryptContext
import mysql.connector
from mysql.connector import Error
from app.Token.verify_api import verify_token

router = APIRouter(prefix="/employee", tags=["employee"], dependencies=[Depends(verify_token)],  # Applies to all endpoints
    responses={401: {"description": "Unauthorized"}})


# Endpoints
@router.get("/", response_model=List[EmployeeSummary])
async def get_all_employees():
    """Get all employees (summary information)"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            SELECT employee_id, first_name, last_name, email, job_title 
            FROM employees
        """)
        employees = cursor.fetchall()
        return employees
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.get("/{employee_id}", response_model=EmployeeResponse)
async def get_employee(employee_id: int):
    """Get detailed information about a specific employee"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            SELECT * FROM employees 
            WHERE employee_id = %s
        """, (employee_id,))
        employee = cursor.fetchone()
        
        if not employee:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found"
            )
            
        return employee
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.post("/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
async def create_employee(employee: EmployeeCreate):
    """Create a new employee"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            INSERT INTO employees (
                first_name, last_name, email, phone_number, 
                hire_date, job_title, department_id, 
                salary, manager_id, status
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            employee.first_name,
            employee.last_name,
            employee.email,
            employee.phone_number,
            employee.hire_date,
            employee.job_title,
            employee.department_id,
            employee.salary,
            employee.manager_id,
            employee.status.value
        ))
        connection.commit()
        
        employee_id = cursor.lastrowid
        cursor.execute("SELECT * FROM employees WHERE employee_id = %s", (employee_id,))
        new_employee = cursor.fetchone()
        return new_employee
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.put("/{employee_id}", response_model=EmployeeResponse)
async def update_employee(employee_id: int, employee: EmployeeUpdate):
    """Update an existing employee"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        # Check if employee exists
        cursor.execute("SELECT * FROM employees WHERE employee_id = %s", (employee_id,))
        if not cursor.fetchone():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found"
            )
        
        # Build dynamic update query
        update_fields = []
        params = []
        
        if employee.first_name is not None:
            update_fields.append("first_name = %s")
            params.append(employee.first_name)
        if employee.last_name is not None:
            update_fields.append("last_name = %s")
            params.append(employee.last_name)
        if employee.email is not None:
            update_fields.append("email = %s")
            params.append(employee.email)
        if employee.phone_number is not None:
            update_fields.append("phone_number = %s")
            params.append(employee.phone_number)
        if employee.job_title is not None:
            update_fields.append("job_title = %s")
            params.append(employee.job_title)
        if employee.department_id is not None:
            update_fields.append("department_id = %s")
            params.append(employee.department_id)
        if employee.salary is not None:
            update_fields.append("salary = %s")
            params.append(employee.salary)
        if employee.manager_id is not None:
            update_fields.append("manager_id = %s")
            params.append(employee.manager_id)
        if employee.status is not None:
            update_fields.append("status = %s")
            params.append(employee.status.value)
            
        if not update_fields:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No fields to update"
            )
            
        query = f"UPDATE employees SET {', '.join(update_fields)} WHERE employee_id = %s"
        params.append(employee_id)
        
        cursor.execute(query, tuple(params))
        connection.commit()
        
        # Return updated employee
        cursor.execute("SELECT * FROM employees WHERE employee_id = %s", (employee_id,))
        updated_employee = cursor.fetchone()
        return updated_employee
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_employee(employee_id: int):
    """Delete an employee"""
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        cursor.execute("DELETE FROM employees WHERE employee_id = %s", (employee_id,))
        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found"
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