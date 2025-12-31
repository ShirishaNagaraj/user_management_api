from fastapi import Depends, Path, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
import os
from core.api_response import access_denied_response
from sqlalchemy.ext.asyncio import AsyncSession
from database.session import get_db_session
from services.user_service import get_user

security = HTTPBearer()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db_session)
):
    try:
        payload = jwt.decode(
            credentials.credentials,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("user_id")
        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token")

        user = await get_user(db, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        return user

    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")


async def authorize_same_user(
    user_id: int = Path(...),
    current_user=Depends(get_current_user)
):
    
    if str(current_user.user_id) != str(user_id):
        raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail=access_denied_response().dict()
    )

    return current_user

