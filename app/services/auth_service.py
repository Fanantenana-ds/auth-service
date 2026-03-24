from typing import Optional, Dict, Any
from datetime import timedelta
from fastapi import HTTPException, status
from app.core.security import security_manager
from app.core.database import redis_client
from app.core.config import settings
from app.models.user import USERS_DB
from app.services.token_service import token_service

class AuthService:
    
    async def login(self, username: str, password: str) -> Dict[str, Any]:
        """Authenticate user and generate tokens"""
        
        # Find user by username or email
        user = USERS_DB.get(username)
        if not user:
            # Try to find by email
            for u in USERS_DB.values():
                if hasattr(u, 'email') and u.email == username:
                    user = u
                    break
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Verify password
        if not security_manager.verify_password(password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Check if user is active
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is disabled"
            )
        
        # Create token data
        token_data = {
            "sub": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role,
            "permissions": user.permissions
        }
        
        # Generate tokens
        access_token = security_manager.create_access_token(token_data)
        refresh_token = security_manager.create_refresh_token(token_data)
        
        # Store tokens in Redis
        ttl = settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60
        await redis_client.set_token(user.id, access_token, ttl)
        
        # Store refresh token (longer TTL)
        refresh_ttl = settings.JWT_REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60
        await redis_client.set_token(f"refresh:{user.id}", refresh_token, refresh_ttl)
        
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "expires_in": ttl,
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "full_name": user.full_name,
                "role": user.role,
                "permissions": user.permissions
            }
        }
    
    async def verify_token(self, token: str) -> Dict[str, Any]:
        """Verify JWT token"""
        
        # Check if token is blacklisted
        if await redis_client.is_blacklisted(token):
            return {
                "valid": False,
                "error": "Token has been revoked"
            }
        
        # Verify token signature
        verification = security_manager.verify_token(token)
        
        if not verification["valid"]:
            return {
                "valid": False,
                "error": verification["error"]
            }
        
        payload = verification["payload"]
        
        # Check token type
        if payload.get("type") != "access":
            return {
                "valid": False,
                "error": "Invalid token type"
            }
        
        # Return user info
        return {
            "valid": True,
            "user": {
                "id": payload.get("sub"),
                "username": payload.get("username"),
                "email": payload.get("email"),
                "role": payload.get("role"),
                "permissions": payload.get("permissions", [])
            }
        }
    
    async def refresh_token(self, refresh_token: str) -> Dict[str, Any]:
        """Refresh access token using refresh token"""
        
        # Verify refresh token
        verification = security_manager.verify_token(refresh_token)
        
        if not verification["valid"]:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )
        
        payload = verification["payload"]
        
        # Check token type
        if payload.get("type") != "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token type"
            )
        
        # Find user
        user_id = payload.get("sub")
        user = None
        for u in USERS_DB.values():
            if u.id == user_id:
                user = u
                break
        
        if not user or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found or inactive"
            )
        
        # Generate new tokens
        token_data = {
            "sub": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role,
            "permissions": user.permissions
        }
        
        new_access_token = security_manager.create_access_token(token_data)
        new_refresh_token = security_manager.create_refresh_token(token_data)
        
        # Update Redis
        ttl = settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60
        await redis_client.set_token(user.id, new_access_token, ttl)
        
        refresh_ttl = settings.JWT_REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60
        await redis_client.set_token(f"refresh:{user.id}", new_refresh_token, refresh_ttl)
        
        return {
            "access_token": new_access_token,
            "refresh_token": new_refresh_token,
            "token_type": "bearer",
            "expires_in": ttl
        }
    
    async def logout(self, token: str, user_id: str) -> Dict[str, Any]:
        """Logout user - blacklist token"""
        
        # Get token TTL
        ttl = await redis_client.get_token_ttl(user_id)
        if ttl > 0:
            await redis_client.blacklist_token(token, ttl)
        
        # Delete token from Redis
        await redis_client.delete_token(user_id)
        await redis_client.delete_token(f"refresh:{user_id}")
        
        return {
            "message": "Logged out successfully",
            "success": True
        }

auth_service = AuthService()