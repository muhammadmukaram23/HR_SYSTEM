from fastapi import APIRouter, HTTPException, status, Depends, Header
from typing import Optional
from app.db import get_connection
from app.models.departments import DepartmentSummary,DepartmentResponse,DepartmentInDB,DepartmentUpdate,DepartmentCreate
from datetime import datetime
from typing import List
from passlib.context import CryptContext
import mysql.connector
from app.Token.verify_api import verify_token
router = APIRouter(prefix="/departments", tags=["departments"], dependencies=[Depends(verify_token)],  # Applies to all endpoints
    responses={401: {"description": "Unauthorized"}})


@router.get("/", response_model=List[DepartmentResponse])
async def get_all_departments():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM departments")
        departments = cursor.fetchall()
        return departments
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.get("/{department_id}", response_model=DepartmentResponse)
async def get_department(department_id: int):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM departments WHERE department_id = %s", (department_id,))
        department = cursor.fetchone()
        
        if not department:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Department not found"
            )
            
        return department
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.post("/", response_model=DepartmentResponse, status_code=status.HTTP_201_CREATED)
async def create_department(department: DepartmentCreate):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute(
            "INSERT INTO departments (department_name, location) VALUES (%s, %s)",
            (department.department_name, department.location)
        )
        connection.commit()
        
        department_id = cursor.lastrowid
        cursor.execute("SELECT * FROM departments WHERE department_id = %s", (department_id,))
        new_department = cursor.fetchone()
        return new_department
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.put("/{department_id}", response_model=DepartmentResponse)
async def update_department(department_id: int, department: DepartmentUpdate):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        # First check if department exists
        cursor.execute("SELECT * FROM departments WHERE department_id = %s", (department_id,))
        if not cursor.fetchone():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Department not found"
            )
        
        # Build dynamic update query
        update_fields = []
        params = []
        
        if department.department_name is not None:
            update_fields.append("department_name = %s")
            params.append(department.department_name)
            
        if department.location is not None:
            update_fields.append("location = %s")
            params.append(department.location)
            
        if not update_fields:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No fields to update"
            )
            
        query = f"UPDATE departments SET {', '.join(update_fields)} WHERE department_id = %s"
        params.append(department_id)
        
        cursor.execute(query, tuple(params))
        connection.commit()
        
        # Return updated department
        cursor.execute("SELECT * FROM departments WHERE department_id = %s", (department_id,))
        updated_department = cursor.fetchone()
        return updated_department
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.delete("/{department_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_department(department_id: int):
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        cursor.execute("DELETE FROM departments WHERE department_id = %s", (department_id,))
        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Department not found"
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