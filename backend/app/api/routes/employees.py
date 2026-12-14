from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.api.dependencies import get_current_owner
from app.models.user import User
from app.schemas.employee import EmployeeCreateRequest
from app.services.employee_service import create_employee

router = APIRouter(prefix="/employees", tags=["Employees"])


@router.post("/", status_code=status.HTTP_201_CREATED)
def add_employee(
    employee_data: EmployeeCreateRequest,
    db: Session = Depends(get_db),
    current_owner: User = Depends(get_current_owner)
):
    try:
        employee = create_employee(
            db=db,
            business_id=current_owner.business_id,
            employee_data=employee_data
        )

        return {
            "message": "Employee created successfully.",
            "employee": {
                "id": employee.id,
                "business_id": employee.business_id,
                "full_name": employee.full_name,
                "email": employee.email,
                "role": employee.role,
                "is_active": employee.is_active
            }
        }

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc)
        )
