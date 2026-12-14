from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.user import User
from app.models.business import Business
from app.utils.token import verify_access_token


bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    db: Session = Depends(get_db)
) -> User:
    """Validate JWT and retrieve the active tenant user."""

    unauthorized = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired authentication credentials.",
        headers={"WWW-Authenticate": "Bearer"}
    )

    if credentials is None:
        raise unauthorized

    payload = verify_access_token(credentials.credentials)

    if payload is None:
        raise unauthorized

    user_id = payload.get("sub")
    business_id = payload.get("business_id")
    token_role = payload.get("role")

    if not user_id or business_id is None or not token_role:
        raise unauthorized

    try:
        user_id = int(user_id)
        business_id = int(business_id)
    except (TypeError, ValueError):
        raise unauthorized

    user = db.query(User).filter(
        User.id == user_id,
        User.business_id == business_id
    ).first()

    if user is None or not user.is_active:
        raise unauthorized

    business = db.query(Business).filter(
        Business.id == business_id
    ).first()

    if business is None or not business.is_active:
        raise unauthorized

    if user.role != token_role:
        raise unauthorized

    return user


def get_current_owner(
    current_user: User = Depends(get_current_user)
) -> User:
    """Allow access only to business owners."""

    if current_user.role != "owner":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only business owners can perform this action."
        )

    return current_user
