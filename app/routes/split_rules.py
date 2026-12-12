
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user

from app.models import (
    SplitRule,
    Wallet,
    Beneficiary,
    User
)

from app.schemas.split_rule import (
    SplitRuleCreate,
    SplitRuleResponse
)


router = APIRouter(
    prefix="/split-rules",
    tags=["Split Rules"]
)


@router.post(
    "/",
    response_model=SplitRuleResponse,
    status_code=status.HTTP_201_CREATED
)
def create_split_rule(
    rule_data: SplitRuleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Verify that the selected destination belongs to the user
    if rule_data.destination_type == "wallet":

        wallet = db.query(Wallet).filter(
            Wallet.id == rule_data.wallet_id,
            Wallet.user_id == current_user.id
        ).first()

        if wallet is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Wallet not found"
            )

    elif rule_data.destination_type == "beneficiary":

        beneficiary = db.query(Beneficiary).filter(
            Beneficiary.id == rule_data.beneficiary_id,
            Beneficiary.user_id == current_user.id
        ).first()

        if beneficiary is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Beneficiary not found"
            )

    # Create the split rule
    new_rule = SplitRule(
        user_id=current_user.id,
        name=rule_data.name.strip(),
        rule_type=rule_data.rule_type,
        amount_kobo=rule_data.amount_kobo,
        percentage=rule_data.percentage,
        destination_type=rule_data.destination_type,
        wallet_id=rule_data.wallet_id,
        beneficiary_id=rule_data.beneficiary_id
    )

    db.add(new_rule)
    db.commit()
    db.refresh(new_rule)

    return new_rule


@router.get(
    "/",
    response_model=list[SplitRuleResponse]
)
def get_split_rules(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    rules = db.query(SplitRule).filter(
        SplitRule.user_id == current_user.id
    ).all()

    return rules

