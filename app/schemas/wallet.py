from pydantic import BaseModel, Field, ConfigDict


class WalletCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    currency: str = Field(default="NGN", min_length=3, max_length=3)


class WalletResponse(BaseModel):
    id: int
    name: str
    currency: str
    balance_kobo: int

    model_config = ConfigDict(from_attributes=True)
