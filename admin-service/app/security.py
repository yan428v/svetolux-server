from datetime import datetime, timedelta, timezone

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.config import settings

_ALGORITHM: str = "HS256"
_TOKEN_TTL: timedelta = timedelta(hours=12)
_bearer: HTTPBearer = HTTPBearer(auto_error=False)


def create_access_token(username: str) -> str:
    expire: datetime = datetime.now(timezone.utc) + _TOKEN_TTL
    payload: dict[str, object] = {"sub": username, "exp": expire}
    return jwt.encode(payload, settings.jwt_secret, algorithm=_ALGORITHM)


def require_auth(
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
) -> str:
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"error": "Missing bearer token", "code": "UNAUTHORIZED"},
        )
    try:
        payload: dict[str, object] = jwt.decode(
            credentials.credentials, settings.jwt_secret, algorithms=[_ALGORITHM]
        )
    except jwt.PyJWTError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"error": f"Invalid token: {exc}", "code": "UNAUTHORIZED"},
        ) from exc
    sub: object = payload.get("sub")
    if not isinstance(sub, str):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"error": "Token missing subject", "code": "UNAUTHORIZED"},
        )
    return sub
