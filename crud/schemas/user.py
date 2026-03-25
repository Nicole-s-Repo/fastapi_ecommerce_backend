import pytz
from typing import Optional
from typing_extensions import Literal
from datetime import datetime
from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
    model_validator,
)


class UserBase(BaseModel):
    first_name: str = Field(..., max_length=50, min_length=3)
    last_name: str = Field(..., max_length=50, min_length=3)
    timezone: str

    @field_validator("timezone")
    @classmethod
    def timezone_must_be_valid(cls, v: str) -> str:
        try:
            pytz.timezone(v)
        except pytz.exceptions.UnknownTimeZoneError:
            raise ValueError("timezone must be valid")
        return v


class UserCreate(UserBase):
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=255)
    is_active: Literal[1] = 1


class UserUpdate(UserBase):
    old_password: Optional[str] = Field(..., max_length=255)
    new_password: Optional[str] = Field(..., max_length=255)

    @model_validator(mode="before")
    @classmethod
    def password_must_be_present_if_old_password_is_present(cls, values: dict) -> dict:
        old_password = values.get("old_password")
        new_password = values.get("new_password")
        if (old_password and not new_password) or (not old_password and new_password):
            raise ValueError("old_password and new_password must be present together")
        return values


class UserInDB(UserBase):
    id: int
    email: str
    is_active: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class User(UserInDB):
    ...
