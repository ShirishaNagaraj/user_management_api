from typing import Optional, Any
from pydantic import BaseModel

#  Generic API Response 
class APIResponse(BaseModel):
    status: bool
    data: Optional[Any] = None
    message: str

#  Combined Response Helpers 
def success_response(data: Optional[Any] = None, message: str = "Success") -> APIResponse:
    """Return a standardized success response"""
    return APIResponse(status=True, data=data, message=message)

def error_response(message: str = "Error") -> APIResponse:
    """Return a standardized error response"""
    return APIResponse(status=False, data=None, message=message)

# Predefined Success Responses 
def register_response(user: Any) -> APIResponse:
    return success_response(
        data={
            "user_id": user.user_id,
            "user_name": user.user_name,
            "user_email": user.user_email,
            "role_id": user.role_id
        },
        message="Successfully registered"
    )

def login_response(token: str) -> APIResponse:
    return success_response(
        data={"access_token": token, "token_type": "bearer"},
        message="Successfully logged in"
    )

def get_user_response(user: Any) -> APIResponse:
    return success_response(
        data={
            "user_id": user.user_id,
            "user_name": user.user_name,
            "role_id": user.role_id
        },
        message="Successfully retrieved"
    )

def update_user_response(user: Any) -> APIResponse:
    return success_response(
        data={
            "user_id": user.user_id,
            "user_name": user.user_name,
            "role_id": user.role_id
        },
        message="Successfully updated"
    )

def delete_user_response() -> APIResponse:
    return success_response(data=None, message="Successfully deleted")

# Predefined Error Responses
def register_usererror_response() -> APIResponse:
    return error_response(message="User with this email already exists")

def login_invalid_credentials_response() -> APIResponse:
    return error_response(message="Invalid credentials")

def invalid_token_response() -> APIResponse:
    return error_response(message="Invalid or expired token")

def user_not_found_response() -> APIResponse:
    return error_response(message="User not found")

def database_error_response() -> APIResponse:
    return error_response(message="Internal server error")

def access_denied_response() -> APIResponse:
    return error_response(message="Access Denied: You cannot view other users' data")
