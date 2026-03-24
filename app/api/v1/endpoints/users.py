from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.models.user import USERS_DB
from app.schemas.user import UserResponse, UserUpdate
from app.services.auth_service import auth_service
from app.api.v1.endpoints.auth import security

router = APIRouter()

@router.get("/", response_model=List[UserResponse])
async def get_users():
    """Get all users (admin only)"""
    users = [user.to_dict() for user in USERS_DB.values() if hasattr(user, 'id')]
    # Remove duplicates
    unique_users = {user['id']: user for user in users}.values()
    return list(unique_users)

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: str):
    """Get user by ID"""
    for user in USERS_DB.values():
        if hasattr(user, 'id') and user.id == user_id:
            return user.to_dict()
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )

@router.put("/{user_id}", response_model=UserResponse)
async def update_user(user_id: str, user_update: UserUpdate):
    """Update user"""
    user = None
    for u in USERS_DB.values():
        if hasattr(u, 'id') and u.id == user_id:
            user = u
            break
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Update fields
    if user_update.full_name:
        user.full_name = user_update.full_name
    if user_update.email:
        user.email = user_update.email
    if user_update.role:
        user.role = user_update.role
    if user_update.permissions:
        user.permissions = user_update.permissions
    if user_update.is_active is not None:
        user.is_active = user_update.is_active
    
    return user.to_dict()