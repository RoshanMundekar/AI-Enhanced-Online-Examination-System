"""
Authentication Service — registration, login, token management.
All DB operations and business rules live here (not in routers).
"""

from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Request
from datetime import datetime, timedelta, timezone
from typing import Optional, Tuple

from app.models.user import User, UserRole
from app.models.refresh_token import RefreshToken
from app.models.activity_log import ActivityLog, LogStatus
from app.schemas.auth import UserRegister, UserLogin, TokenResponse
from app.utils.security import (
    hash_password, verify_password,
    create_access_token, create_refresh_token, decode_token
)
from app.utils.helpers import get_client_ip
from app.config import settings
import logging

logger = logging.getLogger(__name__)


def register_user(db: Session, data: UserRegister, request: Request) -> User:
    """
    Register a new user.
    Raises HTTPException if email already exists.
    """
    existing = db.query(User).filter(User.email == data.email).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists.",
        )

    new_user = User(
        full_name=data.full_name,
        email=data.email,
        hashed_password=hash_password(data.password),
        role=data.role,
        phone=data.phone,
        is_active=True,
        is_verified=False,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    _log_activity(db, new_user.id, "user_registered", "user", new_user.id,
                  f"New {data.role} registered: {data.email}", request)
    logger.info(f"New user registered: {data.email} [{data.role}]")
    return new_user


def login_user(db: Session, data: UserLogin, request: Request) -> TokenResponse:
    """
    Authenticate user credentials and return JWT tokens.
    Logs the login attempt regardless of success.
    """
    user = db.query(User).filter(User.email == data.email).first()

    if not user or not verify_password(data.password, user.hashed_password):
        _log_activity(db, None, "login_failed", "user", None,
                      f"Failed login for email: {data.email}", request, LogStatus.failure)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Your account has been deactivated. Contact administrator.",
        )

    token_data = {"sub": str(user.id), "role": user.role, "email": user.email}
    access_token = create_access_token(token_data)
    refresh_token = create_refresh_token(token_data)

    # Persist refresh token
    expires_at = datetime.now(timezone.utc) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    rt = RefreshToken(user_id=user.id, token=refresh_token, expires_at=expires_at.replace(tzinfo=None))
    db.add(rt)

    # Update last login
    user.last_login = datetime.utcnow()
    db.commit()

    _log_activity(db, user.id, "login_success", "user", user.id,
                  f"User logged in: {user.email}", request)

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
        user_id=user.id,
        role=user.role,
        full_name=user.full_name,
    )


def logout_user(db: Session, refresh_token: str, user_id: int, request: Request) -> None:
    """Revoke the refresh token on logout."""
    rt = db.query(RefreshToken).filter(
        RefreshToken.token == refresh_token,
        RefreshToken.user_id == user_id,
    ).first()
    if rt:
        rt.is_revoked = True
        db.commit()
    _log_activity(db, user_id, "logout", "user", user_id, "User logged out", request)


def refresh_access_token(db: Session, refresh_token_str: str) -> Tuple[str, str]:
    """
    Validate a refresh token and issue a new access + refresh token pair.
    Old refresh token is revoked (rotation strategy).
    """
    payload = decode_token(refresh_token_str)
    if payload is None or payload.get("type") != "refresh":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token.")

    rt = db.query(RefreshToken).filter(
        RefreshToken.token == refresh_token_str,
        RefreshToken.is_revoked == False,
    ).first()
    if rt is None or rt.expires_at < datetime.utcnow():
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token expired or revoked.")

    user = db.query(User).filter(User.id == rt.user_id, User.is_active == True).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found.")

    # Rotate: revoke old, issue new
    rt.is_revoked = True

    token_data = {"sub": str(user.id), "role": user.role, "email": user.email}
    new_access = create_access_token(token_data)
    new_refresh = create_refresh_token(token_data)

    expires_at = datetime.now(timezone.utc) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    new_rt = RefreshToken(user_id=user.id, token=new_refresh, expires_at=expires_at.replace(tzinfo=None))
    db.add(new_rt)
    db.commit()

    return new_access, new_refresh


def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()


def _log_activity(
    db: Session, user_id: Optional[int], action: str,
    entity_type: Optional[str], entity_id: Optional[int],
    description: str, request: Request, log_status: LogStatus = LogStatus.success,
) -> None:
    """Internal helper to write an activity log entry."""
    try:
        log = ActivityLog(
            user_id=user_id,
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            description=description,
            ip_address=get_client_ip(request),
            user_agent=request.headers.get("user-agent", "")[:500],
            status=log_status,
        )
        db.add(log)
        db.commit()
    except Exception as e:
        logger.error(f"Failed to write activity log: {e}")
