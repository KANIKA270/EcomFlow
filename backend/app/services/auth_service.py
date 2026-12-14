from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.business import Business
from app.models.user import User
from app.schemas.auth import BusinessRegisterRequest
from app.utils.security import hash_password, verify_password
from app.utils.token import create_access_token


def register_business(
    db: Session,
    registration: BusinessRegisterRequest
):
    """Create a business and its first owner atomically."""

    business_email = str(
        registration.business_email
    ).strip().lower()

    business_slug = registration.business_slug.strip().lower()

    existing_business = db.query(Business).filter(
        (Business.email == business_email) |
        (Business.slug == business_slug)
    ).first()

    if existing_business:
        raise ValueError(
            "A business with this email or Company ID already exists."
        )

    business = Business(
        name=registration.business_name.strip(),
        slug=business_slug,
        email=business_email,
        is_active=True
    )

    try:
        db.add(business)
        db.flush()

        owner = User(
            business_id=business.id,
            full_name=registration.owner_full_name.strip(),
            email=str(registration.owner_email).strip().lower(),
            hashed_password=hash_password(registration.password),
            role="owner",
            is_active=True
        )

        db.add(owner)
        db.commit()

        db.refresh(business)
        db.refresh(owner)

        return business, owner

    except IntegrityError:
        db.rollback()
        raise

    except Exception:
        db.rollback()
        raise


def login_business(
    db: Session,
    business_slug: str,
    email: str,
    password: str
):
    """Authenticate a user within their own business."""

    business = db.query(Business).filter(
        Business.slug == business_slug.strip().lower()
    ).first()

    if not business or not business.is_active:
        raise ValueError("Invalid Company ID, email, or password.")

    user = db.query(User).filter(
        User.business_id == business.id,
        User.email == email.strip().lower()
    ).first()

    if (
        not user
        or not user.is_active
        or not verify_password(password, user.hashed_password)
    ):
        raise ValueError("Invalid Company ID, email, or password.")

    access_token = create_access_token(
        subject=str(user.id),
        business_id=business.id,
        role=user.role
    )

    return business, user, access_token
