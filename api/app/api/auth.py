from fastapi import APIRouter, Depends, HTTPException, status
from app.core.database import supabase
from app.core.security import get_password_hash, create_access_token, verify_password
from app.schemas.auth import LoginRequest, LoginResponse, Token
from app.core.security import require_admin

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=LoginResponse)
async def login(credentials: LoginRequest):
    result = supabase.table("crew_members").select("*").eq("email", credentials.email).execute()
    if not result.data:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    
    user = result.data[0]
    # In production, store hashed passwords in a separate auth table
    # For MVP, we'll use Supabase Auth directly
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Use Supabase Auth SDK for login. This endpoint is a placeholder."
    )


@router.post("/admin/login", response_model=Token)
async def admin_login(credentials: LoginRequest):
    # Admin auth via Supabase Auth
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Use Supabase Auth SDK for admin login."
    )
