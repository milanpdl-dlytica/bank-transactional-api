
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from uuid import uuid4

app = FastAPI(title="Bank Transaction API")


class TransactionCreate(BaseModel):
    amount: float = Field(gt=0)
    currency: str = "NPR"
    sender: str
    receiver: str


class Transaction(TransactionCreate):
    id: str


@app.post("/transactions", response_model=Transaction)
def create_transaction(data: TransactionCreate):
    transaction = Transaction(
        id=str(uuid4()),
        **data.model_dump()
    )

    return transaction
