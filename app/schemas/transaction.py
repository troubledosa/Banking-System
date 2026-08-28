from datetime import datetime

from pydantic import BaseModel

class TransactionResponse(BaseModel):
    id: int
    account_id: int
    transaction_type: str
    amount: float
    timestamp: datetime