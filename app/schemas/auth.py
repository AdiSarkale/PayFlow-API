from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator
from datetime import datetime
from app.models.Enums import UserRole

class RegisterRequest(BaseModel):

    username : str = Field(
        min_length=3,
        max_length=30,
        )

    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=128
        )

    confirm_password: str

    model_config= ConfigDict(str_strip_whitespace=True)

    @model_validator(mode='after')
    def validate_password(self):
        if self.password != self.confirm_password:
            raise ValueError("Password Doesn't Match")
        return self

class AuthLoginRequst(BaseModel):
    username: EmailStr
    password: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: UserRole
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class LoginResponse(BaseModel):
    access_token : str
    token_type :str = "Bearer"
