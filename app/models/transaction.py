from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey
)
from sqlalchemy.sql import func

from app.core.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    wallet_id = Column(
        Integer,
        ForeignKey("wallets.id"),
        nullable=True
    )

    beneficiary_id = Column(
        Integer,
        ForeignKey("beneficiaries.id"),
        nullable=True
    )

    transaction_type = Column(
        String(30),
        nullable=False
    )

    amount_kobo = Column(
        Integer,
        nullable=False
    )

    status = Column(
        String(20),
        default="pending",
        nullable=False
    )

    reference = Column(
        String(100),
        unique=True,
        nullable=False,
        index=True
    )

    description = Column(
        String(255),
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
