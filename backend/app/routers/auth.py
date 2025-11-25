"""
Authentication routes for user signup and login
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta

from app.database import get_db
from app.models import User, UserRole
from app.schemas import UserCreate, UserLogin, UserResponse, Token
from app.auth import (
    get_password_hash,
    verify_password,
    create_access_token,
    handle_failed_login,
    reset_failed_login_attempts,
    ACCESS_TOKEN_EXPIRE_MINUTES
)

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def signup(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user account.
    
    Args:
        user_data: User registration data (email, password)
        db: Database session
        
    Returns:
        UserResponse: Created user information
        
    Raises:
        HTTPException: If email already exists
    """
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    hashed_password = get_password_hash(user_data.password)
    new_user = User(
        email=user_data.email,
        password_hash=hashed_password,
        role=UserRole.USER,
        preferences={}
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user


@router.post("/login", response_model=Token)
async def login(user_data: UserLogin, db: Session = Depends(get_db)):
    """
    Authenticate user and return JWT token.
    
    Inputs:
        - Email: User's email address
        - Password: User's password
        
    Operations:
        - Verify credentials against database
        - Generate JWT token on success
        - Handle account locking after 5 failed attempts
        - Reset failed attempts counter on successful login
        
    Roles:
        - Differentiate between 'user' and 'admin' roles
        
    Args:
        user_data: Login credentials (email, password)
        db: Database session
        
    Returns:
        Token: JWT access token and token type
        
    Raises:
        HTTPException: If credentials are invalid or account is locked
    """
    # Find user by email
    user = db.query(User).filter(User.email == user_data.email).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Check if account is locked
    if user.account_locked:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is locked due to multiple failed login attempts. Please contact support.",
        )
    
    # Verify password
    if not verify_password(user_data.password, user.password_hash):
        # Handle failed login attempt
        handle_failed_login(db, user)
        
        remaining_attempts = 5 - user.failed_login_attempts
        if remaining_attempts > 0:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=f"Invalid email or password. {remaining_attempts} attempts remaining.",
                headers={"WWW-Authenticate": "Bearer"},
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Account locked due to multiple failed login attempts. Please contact support.",
            )
    
    # Reset failed login attempts on successful login
    reset_failed_login_attempts(db, user)
    
    # Create access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={
            "sub": user.email,
            "user_id": user.id,
            "role": user.role.value
        },
        expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/admin/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def admin_signup(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    Register a new admin account.
    Note: In production, this should be protected or removed.
    
    Args:
        user_data: Admin registration data (email, password)
        db: Database session
        
    Returns:
        UserResponse: Created admin user information
        
    Raises:
        HTTPException: If email already exists
    """
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new admin user
    hashed_password = get_password_hash(user_data.password)
    new_admin = User(
        email=user_data.email,
        password_hash=hashed_password,
        role=UserRole.ADMIN,
        preferences={}
    )
    
    db.add(new_admin)
    db.commit()
    db.refresh(new_admin)
    
    return new_admin