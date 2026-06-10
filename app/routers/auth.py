"""
Authentication Router — registration, login, logout, token refresh.
Handles both JSON API responses and cookie-based browser sessions.
"""

from fastapi import APIRouter, Depends, Request, Response, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.auth import UserRegister, UserLogin, TokenResponse, RefreshTokenRequest, UserResponse
from app.services.auth_service import register_user, login_user, logout_user, refresh_access_token
from app.utils.dependencies import get_current_active_user
from app.models.user import User
from app.config import settings

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(data: UserRegister, request: Request, db: Session = Depends(get_db)):
    """Register a new user account (Admin, Teacher, or Student)."""
    user = register_user(db, data, request)
    return user


@router.post("/login", response_model=TokenResponse)
async def login(data: UserLogin, request: Request, response: Response, db: Session = Depends(get_db)):
    """
    Authenticate and return JWT tokens.
    Also sets httpOnly cookie for browser-based access.
    """
    tokens = login_user(db, data, request)

    # Set secure httpOnly cookie for browser flows
    response.set_cookie(
        key="access_token",
        value=tokens.access_token,
        httponly=True,
        secure=not settings.DEBUG,   # HTTPS in production
        samesite="lax",
        max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
    )
    response.set_cookie(
        key="refresh_token",
        value=tokens.refresh_token,
        httponly=True,
        secure=not settings.DEBUG,
        samesite="lax",
        max_age=settings.REFRESH_TOKEN_EXPIRE_DAYS * 86400,
    )
    return tokens


@router.post("/logout")
async def logout(
    request: Request,
    response: Response,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Revoke refresh token and clear auth cookies."""
    refresh_token = request.cookies.get("refresh_token", "")
    logout_user(db, refresh_token, current_user.id, request)
    response.delete_cookie("access_token")
    response.delete_cookie("refresh_token")
    return {"message": "Logged out successfully."}


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(data: RefreshTokenRequest, response: Response, db: Session = Depends(get_db)):
    """Issue a new access token using a valid refresh token."""
    new_access, new_refresh = refresh_access_token(db, data.refresh_token)
    response.set_cookie(
        key="access_token",
        value=new_access,
        httponly=True,
        secure=not settings.DEBUG,
        samesite="lax",
        max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
    )
    return {"access_token": new_access, "refresh_token": new_refresh, "token_type": "bearer"}


@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_active_user)):
    """Return the currently authenticated user's profile."""
    return current_user
