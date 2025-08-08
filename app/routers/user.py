from fastapi import APIRouter, HTTPException, status, Depends, Header
from typing import Optional
from app.db import get_connection
from app.models.user import UserResponse,UserInDB,UserUpdate,UserCreate,UserRole
from app.Token.verify_api import verify_token
from datetime import datetime
from typing import List
from passlib.context import CryptContext
import mysql.connector
from mysql.connector import Error
from passlib.context import CryptContext

router = APIRouter(prefix="/user", tags=["user"], dependencies=[Depends(verify_token)],  # Applies to all endpoints
    responses={401: {"description": "Unauthorized"}})


# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

router = APIRouter(
    prefix="/api/users",
    tags=["users"]
)

def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str):
    return pwd_context.hash(password)

@router.get("/", response_model=List[UserResponse])
async def get_all_users():
    """Get all users (Admin only)"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            SELECT user_id, username, role, employee_id
            FROM users
        """)
        users = cursor.fetchall()
        return users
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int):
    """Get a specific user by ID"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            SELECT user_id, username, role, employee_id
            FROM users
            WHERE user_id = %s
        """, (user_id,))
        user = cursor.fetchone()
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
            
        return user
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate):
    """Create a new user (Admin only)"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        # Check if username already exists
        cursor.execute("SELECT * FROM users WHERE username = %s", (user.username,))
        if cursor.fetchone():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already exists"
            )
        
        # Hash the password
        hashed_password = get_password_hash(user.password)
        
        cursor.execute("""
            INSERT INTO users (
                username, password_hash, role, employee_id
            ) VALUES (%s, %s, %s, %s)
        """, (
            user.username,
            hashed_password,
            user.role.value,
            user.employee_id
        ))
        connection.commit()
        
        user_id = cursor.lastrowid
        cursor.execute("""
            SELECT user_id, username, role, employee_id
            FROM users WHERE user_id = %s
        """, (user_id,))
        new_user = cursor.fetchone()
        return new_user
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.put("/{user_id}", response_model=UserResponse)
async def update_user(user_id: int, user: UserUpdate):
    """Update a user (Admin only)"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        # Check if user exists
        cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
        existing_user = cursor.fetchone()
        if not existing_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Build dynamic update query
        update_fields = []
        params = []
        
        if user.username is not None:
            # Check if new username is available
            cursor.execute("""
                SELECT * FROM users 
                WHERE username = %s AND user_id != %s
            """, (user.username, user_id))
            if cursor.fetchone():
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Username already taken"
                )
            update_fields.append("username = %s")
            params.append(user.username)
            
        if user.password is not None:
            hashed_password = get_password_hash(user.password)
            update_fields.append("password_hash = %s")
            params.append(hashed_password)
            
        if user.role is not None:
            update_fields.append("role = %s")
            params.append(user.role.value)
            
        if user.employee_id is not None:
            update_fields.append("employee_id = %s")
            params.append(user.employee_id)
            
        if not update_fields:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No fields to update"
            )
            
        query = f"UPDATE users SET {', '.join(update_fields)} WHERE user_id = %s"
        params.append(user_id)
        
        cursor.execute(query, tuple(params))
        connection.commit()
        
        # Return updated user
        cursor.execute("""
            SELECT user_id, username, role, employee_id
            FROM users WHERE user_id = %s
        """, (user_id,))
        updated_user = cursor.fetchone()
        return updated_user
    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {e}"
        )
    finally:
        cursor.close()
        connection.close()

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int):
    """Delete a user (Admin only)"""
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        cursor.execute("DELETE FROM users WHERE user_id = %s", (user_id,))
        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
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
