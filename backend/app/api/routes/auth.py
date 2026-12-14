from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.session import get_db
from app.schemas.auth import (
    BusinessRegisterRequest,
    BusinessLoginRequest,
    TokenResponse
)
from app.services.auth_service import (
    register_business,
    login_business
)

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(
    registration: BusinessRegisterRequest,
    db: Session = Depends(get_db)
):
    try:
        business, owner = register_business(db, registration)

        return {
            "message": "Business registered successfully.",
            "business": {
                "id": business.id,
                "name": business.name,
                "company_id": business.slug
            },
            "owner": {
                "id": owner.id,
                "full_name": owner.full_name,
                "email": owner.email,
                "role": owner.role
            }
        }

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc)
        )

    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Business registration conflicts with an existing record."
        )


@router.post("/login", response_model=TokenResponse)
def login(
    credentials: BusinessLoginRequest,
    db: Session = Depends(get_db)
):
    try:
        business, user, access_token = login_business(
            db=db,
            business_slug=credentials.business_slug,
            email=str(credentials.email),
            password=credentials.password
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }

    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Company ID, email, or password.",
            headers={"WWW-Authenticate": "Bearer"}
        )

# Protected endpoint: current authenticated user
from fastapi import Depends
from app.api.dependencies import get_current_user
from app.models.user import User


@router.get("/me")
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return {
        "user_id": current_user.id,
        "business_id": current_user.business_id,
        "full_name": current_user.full_name,
        "email": current_user.email,
        "role": current_user.role
    }
