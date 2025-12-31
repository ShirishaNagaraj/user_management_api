from fastapi import APIRouter, Depends, Body
# APIRouter → define API routes
# Depends → dependency injection
# Body → read request body

from sqlalchemy.ext.asyncio import AsyncSession
# Async DB session

from core.decorators.api_logger import api_logger
# API logging decorator

from database.session import get_db_session
# DB session dependency

from controllers.user_controller import (
    user_register,
    user_login,
    user_get,
    user_update,
    user_delete
)

from schemas.user_schema import (
    UserCreateRequest,
    LoginRequest,
    UserUpdateRequest
)

#  IMPORT AUTH DEPENDENCIES
from core.dependencies.authorization_dependency import (
    get_current_user,
    authorize_same_user
)

# Router instance
router = APIRouter(
    responses={200: {"content": None}, 422: {"content": None}},
    tags=["Users"]
)

# ---------------- PUBLIC ROUTES ----------------

@router.post("/users")
@api_logger
async def register_user(
    request: UserCreateRequest = Body(...),
    db: AsyncSession = Depends(get_db_session)
):
    return await user_register(request, db)


@router.post("/login")
@api_logger
async def login_user(
    request: LoginRequest = Body(...),
    db: AsyncSession = Depends(get_db_session)
):
    return await user_login(request, db)


# ---------------- PROTECTED ROUTES ----------------
# ⭐ Depends(get_current_user) is REQUIRED for Swagger "Authorize" button

@router.get(
    "/users/{user_id}",
    dependencies=[Depends(get_current_user)]
)
@api_logger
async def get_user(
    user_id: int,
    current_user=Depends(authorize_same_user),
    db: AsyncSession = Depends(get_db_session)
):
    return await user_get(user_id, db)


@router.put(
    "/users/{user_id}",
    dependencies=[Depends(get_current_user)]
)
@api_logger
async def update_user(
    user_id: int,
    request: UserUpdateRequest = Body(...),
    current_user=Depends(authorize_same_user),
    db: AsyncSession = Depends(get_db_session)
):
    return await user_update(user_id, request, db)


@router.delete(
    "/users/{user_id}",
    dependencies=[Depends(get_current_user)]
)
@api_logger
async def delete_user(
    user_id: int,
    db: AsyncSession = Depends(get_db_session)
):
    return await user_delete(user_id, db)
