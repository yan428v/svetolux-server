from fastapi import APIRouter, HTTPException, status

from app.config import settings
from app.schemas import LoginRequest, TokenResponse
from app.security import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse)
async def login(payload: LoginRequest) -> TokenResponse:
    if (
        payload.username != settings.admin_username
        or payload.password != settings.admin_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"error": "Invalid username or password", "code": "INVALID_CREDENTIALS"},
        )
    return TokenResponse(access_token=create_access_token(payload.username))
