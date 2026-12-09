from pydantic import BaseModel, Field


class TransactionCreate(BaseModel):
    amount: float = Field(gt=0)
    currency: str = "NPR"
    sender: str = Field(min_length=1)
    receiver: str = Field(min_length=1)


class Transaction(TransactionCreate):
    id: str