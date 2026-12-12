from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models import Beneficiary, User
from app.schemas.beneficiary import (
    BeneficiaryCreate,
    BeneficiaryResponse
)


router = APIRouter(
    prefix="/beneficiaries",
    tags=["Beneficiaries"]
)


@router.post(
    "/",
    response_model=BeneficiaryResponse,
    status_code=status.HTTP_201_CREATED
)
def create_beneficiary(
    beneficiary_data: BeneficiaryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    beneficiary = Beneficiary(
        user_id=current_user.id,
        name=beneficiary_data.name.strip(),
        bank_name=beneficiary_data.bank_name.strip(),
        account_number=beneficiary_data.account_number,
        bank_code=beneficiary_data.bank_code
    )

    db.add(beneficiary)
    db.commit()
    db.refresh(beneficiary)

    return beneficiary


@router.get(
    "/",
    response_model=list[BeneficiaryResponse]
)
def get_beneficiaries(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    beneficiaries = db.query(Beneficiary).filter(
        Beneficiary.user_id == current_user.id
    ).all()

    return beneficiaries
