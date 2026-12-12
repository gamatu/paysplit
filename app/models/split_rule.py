from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    ForeignKey,
    Numeric
)
from sqlalchemy.sql import func

from app.core.database import Base


class SplitRule(Base):
    __tablename__ = "split_rules"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    name = Column(String(100), nullable=False)

    rule_type = Column(String(20), nullable=False)

    amount_kobo = Column(Integer, nullable=True)

    percentage = Column(Numeric(5, 2), nullable=True)

    destination_type = Column(String(20), nullable=False)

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

    is_active = Column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
