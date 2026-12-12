from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models import SplitRule, User
from app.services.split_engine import calculate_split

from app.schemas.split import (
    SplitCalculationRequest,
    SplitCalculationResponse
)


router = APIRouter(
    prefix="/splits",
    tags=["Splits"]
)


@router.post(
    "/calculate",
    response_model=SplitCalculationResponse
)
def calculate_user_split(
    request: SplitCalculationRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Retrieve only this user's active split rules
    rules = db.query(SplitRule).filter(
        SplitRule.user_id == current_user.id,
        SplitRule.is_active == True
    ).all()

    try:
        result = calculate_split(
            salary_kobo=request.salary_kobo,
            rules=rules
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return result
