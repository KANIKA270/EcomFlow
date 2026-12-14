from pydantic import BaseModel, EmailStr, Field, field_validator


class BusinessRegisterRequest(BaseModel):
    business_name: str = Field(min_length=2, max_length=150)
    business_slug: str = Field(
        min_length=3,
        max_length=80,
        pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$"
    )
    business_email: EmailStr
    owner_full_name: str = Field(min_length=2, max_length=150)
    owner_email: EmailStr
    password: str = Field(min_length=8, max_length=128)

    @field_validator("password")
    @classmethod
    def validate_password_bytes(cls, password: str) -> str:
        if len(password.encode("utf-8")) > 72:
            raise ValueError(
                "Password must not exceed 72 UTF-8 bytes."
            )
        return password


class BusinessLoginRequest(BaseModel):
    business_slug: str = Field(min_length=3, max_length=80)
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
