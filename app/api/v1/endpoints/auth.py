from fastapi import APIRouter, Depends, HTTPException, status, Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
from app.schemas.auth import (
    LoginRequest, LoginResponse, VerifyTokenResponse,
    LogoutResponse, RefreshTokenRequest
)
from app.services.auth_service import auth_service

router = APIRouter()
security = HTTPBearer()

@router.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest):
    """
    Authenticate user and get access token
    """
    result = await auth_service.login(request.username, request.password)
    return result

@router.post("/verify", response_model=VerifyTokenResponse)
async def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Verify JWT token validity
    """
    token = credentials.credentials
    result = await auth_service.verify_token(token)
    return result

@router.post("/refresh", response_model=LoginResponse)
async def refresh_token(request: RefreshTokenRequest):
    """
    Refresh access token using refresh token
    """
    result = await auth_service.refresh_token(request.refresh_token)
    return result

@router.post("/logout", response_model=LogoutResponse)
async def logout(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    user_id: Optional[str] = Header(None, alias="X-User-Id")
):
    """
    Logout user - blacklist current token
    """
    token = credentials.credentials
    
    # If user_id is provided in header, use it
    # Otherwise extract from token
    if not user_id:
        verification = await auth_service.verify_token(token)
        if verification["valid"] and verification["user"]:
            user_id = verification["user"].get("id")
    
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User ID not found"
        )
    
    result = await auth_service.logout(token, user_id)
    return result

@router.get("/me")
async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Get current authenticated user info
    """
    token = credentials.credentials
    verification = await auth_service.verify_token(token)
    
    if not verification["valid"]:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=verification.get("error", "Invalid token")
        )
    
    return verification["user"]