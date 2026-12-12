from pydantic import BaseModel, Field, model_validator, ConfigDict
from typing import Optional, Literal


class SplitRuleCreate(BaseModel):

    name: str = Field(min_length=2, max_length=100)

    rule_type: Literal["fixed", "percentage"]

    amount_kobo: Optional[int] = Field(default=None, gt=0)

    percentage: Optional[float] = Field(
        default=None,
        gt=0,
        le=100
    )

    destination_type: Literal["wallet", "beneficiary"]

    wallet_id: Optional[int] = None

    beneficiary_id: Optional[int] = None

    @model_validator(mode="after")
    def validate_rule(self):

        if self.rule_type == "fixed":
            if self.amount_kobo is None or self.percentage is not None:
                raise ValueError(
                    "Fixed rules require amount_kobo only"
                )

        if self.rule_type == "percentage":
            if self.percentage is None or self.amount_kobo is not None:
                raise ValueError(
                    "Percentage rules require percentage only"
                )

        if self.destination_type == "wallet":
            if self.wallet_id is None or self.beneficiary_id is not None:
                raise ValueError(
                    "Wallet rules require wallet_id only"
                )

        if self.destination_type == "beneficiary":
            if self.beneficiary_id is None or self.wallet_id is not None:
                raise ValueError(
                    "Beneficiary rules require beneficiary_id only"
                )

        return self


class SplitRuleResponse(BaseModel):

    id: int
    name: str
    rule_type: str
    amount_kobo: Optional[int]
    percentage: Optional[float]
    destination_type: str
    wallet_id: Optional[int]
    beneficiary_id: Optional[int]
    is_active: bool

    model_config = ConfigDict(from_attributes=True)
