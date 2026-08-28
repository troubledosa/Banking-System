from pydantic import BaseModel, Field

class AccountResponse(BaseModel):
    id: int = Field(gt=0)
    user_id: int = Field(gt=0)
    balance: float = Field(ge=0)

class AccountCreate(BaseModel):
    user_id: int = Field(gt=0)
    balance:float = Field(ge=0)

class AmountRequest(BaseModel):
    amount: float = Field(gt=0)

class TransferRequest(BaseModel):
    from_account_id: int = Field(gt=0)
    to_account_id: int = Field(gt=0)
    amount: float = Field(gt=0)