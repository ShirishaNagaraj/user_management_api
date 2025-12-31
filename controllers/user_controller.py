from sqlalchemy.ext.asyncio import AsyncSession
# Async database session type used for type hinting

from services import user_service
# Imports service layer which contains business logic

from schemas.user_schema import (
    UserCreateRequest,      # Request schema for user registration
    LoginRequest,           # Request schema for login
    UserUpdateRequest)    # Request schema for updating user
from core.api_response import (register_response,      # Success response for register
    login_response,         # Success response for login
    get_user_response,      # Success response for get user
    update_user_response,   # Success response for update
    delete_user_response    # Success response for delete
)
# Imports request and response schemas
from utils.security import create_access_token


# Register User Handler 
async def user_register(request: UserCreateRequest, db: AsyncSession):
    user = await user_service.create_user(
        db,
        request.user_name,
        request.user_email,
        request.user_password,
        request.role_id
    )
    # If service returned an error response (status=False)
    # Example: email already exists
    if getattr(user, "status", None) is False:
        return user
        # Return error APIResponse directly to router

    # If user creation succeeded
    return register_response(user)
    # Converts user object into success APIResponse


# ---------------- Login User Handler ----------------
async def user_login(request: LoginRequest, db: AsyncSession):
    # Authenticate user using email and password
    user = await user_service.authenticate_user(
        db,
        request.user_email,
        request.user_password
    )

    # If authentication failed
    if getattr(user, "status", None) is False:
        return user
        # Return "Invalid credentials" response

    # Generate JWT token for authenticated user
    token = create_access_token(user.user_id)

    # Return success login response with token
    return login_response(token)


# Get User Handler 
async def user_get(user_id: int, db: AsyncSession):
    # Fetch user from database by user_id
    user = await user_service.get_user(db, user_id)

    # If user not found
    if getattr(user, "status", None) is False:
        return user
        # Return "User not found" response

    # Return success response with user data
    return get_user_response(user)


# Update User Handler 
async def user_update(user_id: int, request: UserUpdateRequest, db: AsyncSession):
    # Call service layer to update user
    user = await user_service.update_user(
        db,
        user_id,
        request.user_name,
        request.user_password
    )
    # If update service returned an error
    if getattr(user, "status", None) is False:
        return user
        # Return service error response

    # Return success response after update
    return update_user_response(user)


# Delete User Handler 
async def user_delete(user_id: int, db: AsyncSession):
    # Perform soft delete on user (is_active=False)
    user = await user_service.delete_user(db, user_id)

    # If deletion failed or user not found
    if getattr(user, "status", None) is False:
        return user
        # Return error response

    # Return success delete response
    return delete_user_response()
