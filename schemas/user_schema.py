from pydantic import BaseModel, EmailStr, Field, validator

# ---------------- Request Schemas ----------------

class UserCreateRequest(BaseModel):
    user_name: str = Field(..., min_length=8)
    user_email: EmailStr
    user_password: str = Field(..., min_length=8)
    role_id: int = Field(..., example=2)

    # ---------------- Validators ----------------
    @validator("user_name")
    def validate_user_name(cls, user_name):
        print("test ****************123")
        if len(user_name) < 8:
            raise ValueError("User name must be at least 8 characters")
        return user_name

    @validator("user_password")
    def validate_user_password(cls, user_password):
        if len(user_password) < 8:
            raise ValueError("Password must be at least 8 characters")
        return user_password


class LoginRequest(BaseModel):
    user_email: EmailStr
    user_password: str = Field(..., min_length=8)

    @validator("user_password")
    def validate_user_password(cls, user_password):
        if len(user_password) < 8:
            raise ValueError("Password must be at least 8 characters")
        return user_password


class UserUpdateRequest(BaseModel):
    user_name: str = Field(..., min_length=8)
    user_password: str = Field(..., min_length=8)

    @validator("user_name")
    def validate_user_name(cls, user_name):
        if len(user_name) < 8:
            raise ValueError("User name must be at least 8 characters")
        return user_name

    @validator("user_password")
    def validate_user_password(cls, user_password):
        if len(user_password) < 8:
            raise ValueError("Password must be at least 8 characters")
        return user_password


# ---------------- Token Response ----------------

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
