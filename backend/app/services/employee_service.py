from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.user import User
from app.schemas.employee import EmployeeCreateRequest
from app.utils.security import hash_password


def create_employee(
    db: Session,
    business_id: int,
    employee_data: EmployeeCreateRequest
):
    """Create an employee inside the authenticated business."""

    email = str(employee_data.email).strip().lower()

    existing_employee = db.query(User).filter(
        User.business_id == business_id,
        User.email == email
    ).first()

    if existing_employee:
        raise ValueError(
            "An employee with this email already exists."
        )

    employee = User(
        business_id=business_id,
        full_name=employee_data.full_name.strip(),
        email=email,
        hashed_password=hash_password(employee_data.password),
        role="agent",
        is_active=True
    )

    try:
        db.add(employee)
        db.commit()
        db.refresh(employee)
        return employee

    except IntegrityError:
        db.rollback()
        raise ValueError(
            "An employee with this email already exists."
        )

    except Exception:
        db.rollback()
        raise
