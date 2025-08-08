from fastapi import APIRouter, HTTPException, status, Depends, Header
from typing import Optional
from app.db import get_connection
from app.models.leaves import LeaveType,LeaveStatus,LeaveCreate, LeaveUpdate,LeaveResponse
from app.models.employee import EmployeeSummary, EmployeeResponse, EmployeeInDB, EmployeeUpdate, EmployeeCreate
from datetime import datetime
from typing import List
from passlib.context import CryptContext
import mysql.connector
from app.Token.verify_api import verify_token

router = APIRouter(prefix="/leaves", tags=["leaves"], dependencies=[Depends(verify_token)],  # Applies to all endpoints
    responses={401: {"description": "Unauthorized"}})

@router.get("/", response_model=List[LeaveResponse])
async def get_all_leave_requests():
    """Get all leave requests"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM leave_requests")
        leaves = cursor.fetchall()
        return leaves
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.get("/{leave_id}", response_model=LeaveResponse)
async def get_leave_request(leave_id: int):
    """Get a specific leave request"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM leave_requests WHERE leave_id = %s", (leave_id,))
        leave = cursor.fetchone()
        
        if not leave:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Leave request not found"
            )
            
        return leave
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.post("/", response_model=LeaveResponse, status_code=status.HTTP_201_CREATED)
async def create_leave_request(leave: LeaveCreate):
    """Create a new leave request"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            INSERT INTO leave_requests (
                employee_id, leave_type, start_date, 
                end_date, reason, status
            ) VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            leave.employee_id,
            leave.leave_type.value,
            leave.start_date,
            leave.end_date,
            leave.reason,
            leave.status.value
        ))
        connection.commit()
        
        leave_id = cursor.lastrowid
        cursor.execute("SELECT * FROM leave_requests WHERE leave_id = %s", (leave_id,))
        new_leave = cursor.fetchone()
        return new_leave
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.put("/{leave_id}", response_model=LeaveResponse)
async def update_leave_request(leave_id: int, leave: LeaveUpdate):
    """Update a leave request"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        # Check if leave exists
        cursor.execute("SELECT * FROM leave_requests WHERE leave_id = %s", (leave_id,))
        if not cursor.fetchone():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Leave request not found"
            )
        
        # Build dynamic update query
        update_fields = []
        params = []
        
        if leave.leave_type is not None:
            update_fields.append("leave_type = %s")
            params.append(leave.leave_type.value)
        if leave.start_date is not None:
            update_fields.append("start_date = %s")
            params.append(leave.start_date)
        if leave.end_date is not None:
            update_fields.append("end_date = %s")
            params.append(leave.end_date)
        if leave.reason is not None:
            update_fields.append("reason = %s")
            params.append(leave.reason)
            
        if not update_fields:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No fields to update"
            )
            
        query = f"UPDATE leave_requests SET {', '.join(update_fields)} WHERE leave_id = %s"
        params.append(leave_id)
        
        cursor.execute(query, tuple(params))
        connection.commit()
        
        # Return updated leave
        cursor.execute("SELECT * FROM leave_requests WHERE leave_id = %s", (leave_id,))
        updated_leave = cursor.fetchone()
        return updated_leave
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.delete("/{leave_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_leave_request(leave_id: int):
    """Cancel a leave request"""
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        cursor.execute("DELETE FROM leave_requests WHERE leave_id = %s", (leave_id,))
        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Leave request not found"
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

@router.put("/{leave_id}/approve", response_model=LeaveResponse)
async def approve_leave_request(leave_id: int):
    """Approve a leave request"""
    return await update_leave_status(leave_id, LeaveStatus.approved)

@router.put("/{leave_id}/reject", response_model=LeaveResponse)
async def reject_leave_request(leave_id: int):
    """Reject a leave request"""
    return await update_leave_status(leave_id, LeaveStatus.rejected)

async def update_leave_status(leave_id: int, status: LeaveStatus):
    """Helper function to update leave status"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            UPDATE leave_requests 
            SET status = %s 
            WHERE leave_id = %s
        """, (status.value, leave_id))
        
        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Leave request not found"
            )
            
        connection.commit()
        
        cursor.execute("SELECT * FROM leave_requests WHERE leave_id = %s", (leave_id,))
        updated_leave = cursor.fetchone()
        return updated_leave
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()