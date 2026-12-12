from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models import Wallet, User
from app.schemas.wallet import WalletCreate, WalletResponse


router = APIRouter(
    prefix="/wallets",
    tags=["Wallets"]
)


@router.post(
    "/",
    response_model=WalletResponse,
    status_code=status.HTTP_201_CREATED
)
def create_wallet(
    wallet_data: WalletCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    wallet = Wallet(
        user_id=current_user.id,
        name=wallet_data.name.strip(),
        currency=wallet_data.currency.upper(),
        balance_kobo=0
    )

    db.add(wallet)
    db.commit()
    db.refresh(wallet)

    return wallet


@router.get("/", response_model=list[WalletResponse])
def get_wallets(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    wallets = db.query(Wallet).filter(
        Wallet.user_id == current_user.id
    ).all()

    return wallets
