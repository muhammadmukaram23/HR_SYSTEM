from fastapi import APIRouter, HTTPException, status, Depends, Header
from typing import Optional
from app.db import get_connection
from app.models.attendance import AttendanceCreate, AttendanceUpdate, AttendanceResponse, CompanyAttendanceReport
from app.models.employee import EmployeeSummary, EmployeeResponse, EmployeeInDB, EmployeeUpdate, EmployeeCreate
from datetime import datetime
from typing import List
from passlib.context import CryptContext
from mysql.connector import Error  
import mysql.connector
from app.Token.verify_api import verify_token

router = APIRouter(prefix="/attendance", tags=["attendance"],dependencies=[Depends(verify_token)],  # Applies to all endpoints
    responses={401: {"description": "Unauthorized"}})
@router.get("/", response_model=List[AttendanceResponse])
async def get_all_attendance():
    """Get all attendance records"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            SELECT 
                attendance_id,
                employee_id,
                attendance_date,
                TIME(check_in) as check_in,
                TIME(check_out) as check_out,
                status,
                remarks
            FROM attendance
        """)
        records = cursor.fetchall()
        return records
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.get("/{employee_id}", response_model=List[AttendanceResponse])
async def get_employee_attendance(employee_id: int):
    """Get attendance records for a specific employee"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            SELECT 
                attendance_id,
                employee_id,
                attendance_date,
                TIME(check_in) as check_in,
                TIME(check_out) as check_out,
                status,
                remarks
            FROM attendance 
            WHERE employee_id = %s
            ORDER BY attendance_date DESC
        """, (employee_id,))
        records = cursor.fetchall()
        
        if not records:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No attendance records found for this employee"
            )
            
        return records
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.post("/", response_model=AttendanceResponse, status_code=status.HTTP_201_CREATED)
async def mark_attendance(attendance: AttendanceCreate):
    """Create a new attendance record"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        # Check if attendance already exists for this date
        cursor.execute("""
            SELECT * FROM attendance 
            WHERE employee_id = %s AND attendance_date = %s
        """, (attendance.employee_id, attendance.attendance_date))
        
        if cursor.fetchone():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Attendance already marked for this date"
            )
        
        cursor.execute("""
            INSERT INTO attendance (
                employee_id, attendance_date, 
                check_in, check_out, status, remarks
            ) VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            attendance.employee_id,
            attendance.attendance_date,
            attendance.check_in,
            attendance.check_out,
            attendance.status.value,
            attendance.remarks
        ))
        connection.commit()
        
        attendance_id = cursor.lastrowid
        cursor.execute("""
            SELECT 
                attendance_id,
                employee_id,
                attendance_date,
                TIME(check_in) as check_in,
                TIME(check_out) as check_out,
                status,
                remarks
            FROM attendance WHERE attendance_id = %s
        """, (attendance_id,))
        new_record = cursor.fetchone()
        return new_record
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.put("/{attendance_id}", response_model=AttendanceResponse)
async def update_attendance(attendance_id: int, attendance: AttendanceUpdate):
    """Update an existing attendance record"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        # Check if record exists
        cursor.execute("SELECT * FROM attendance WHERE attendance_id = %s", (attendance_id,))
        if not cursor.fetchone():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Attendance record not found"
            )
        
        # Build dynamic update query
        update_fields = []
        params = []
        
        if attendance.check_in is not None:
            update_fields.append("check_in = %s")
            params.append(attendance.check_in)
        if attendance.check_out is not None:
            update_fields.append("check_out = %s")
            params.append(attendance.check_out)
        if attendance.status is not None:
            update_fields.append("status = %s")
            params.append(attendance.status.value)
        if attendance.remarks is not None:
            update_fields.append("remarks = %s")
            params.append(attendance.remarks)
            
        if not update_fields:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No fields to update"
            )
            
        query = f"UPDATE attendance SET {', '.join(update_fields)} WHERE attendance_id = %s"
        params.append(attendance_id)
        
        cursor.execute(query, tuple(params))
        connection.commit()
        
        # Return updated record
        cursor.execute("""
            SELECT 
                attendance_id,
                employee_id,
                attendance_date,
                TIME(check_in) as check_in,
                TIME(check_out) as check_out,
                status,
                remarks
            FROM attendance WHERE attendance_id = %s
        """, (attendance_id,))
        updated_record = cursor.fetchone()
        return updated_record
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.get("/report/company", response_model=List[CompanyAttendanceReport])
async def get_company_attendance_report():
    """Generate company-wide attendance report for all employees"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            SELECT 
                employee_id, 
                COUNT(*) AS total_days,
                SUM(status = 'Present') AS present_days,
                SUM(status = 'Absent') AS absent_days,
                SUM(status = 'Leave') AS leave_days
            FROM attendance
            GROUP BY employee_id
        """)
        
        raw_report = cursor.fetchall()
        
        # Calculate attendance rate for each employee
        report = []
        for record in raw_report:
            rate = CompanyAttendanceReport.calculate_rate(
                record['present_days'], 
                record['total_days']
            )
            report.append({
                **record,
                'attendance_rate': rate
            })
            
        return report
        
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()