from pydantic import BaseModel, Field, ConfigDict


class BeneficiaryCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)

    bank_name: str = Field(min_length=2, max_length=100)

    account_number: str = Field(
        min_length=10,
        max_length=10,
        pattern=r"^\d{10}$"
    )

    bank_code: str = Field(min_length=3, max_length=20)


class BeneficiaryResponse(BaseModel):
    id: int
    name: str
    bank_name: str
    account_number: str
    bank_code: str

    model_config = ConfigDict(from_attributes=True)
