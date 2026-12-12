from pydantic import BaseModel, Field


class SplitCalculationRequest(BaseModel):
    salary_kobo: int = Field(gt=0)


class SplitAllocationResponse(BaseModel):
    rule_id: int
    rule_name: str
    destination_type: str
    wallet_id: int | None
    beneficiary_id: int | None
    amount_kobo: int


class SplitCalculationResponse(BaseModel):
    salary_kobo: int
    total_allocated_kobo: int
    remaining_balance_kobo: int
    allocations: list[SplitAllocationResponse]
