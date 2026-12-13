from fastapi import FastAPI

from bank_transaction_api.schemas import (
    Transaction,
    TransactionCreate,
)
from bank_transaction_api.services import create_transaction

app = FastAPI(title="Bank Transaction API")



@app.get("/health")
def health_check():
    return {"status": "healthy"}
@app.get("/")
def root():
    return {"message": "Welcome to the Bank Transaction API! (This was generated with cicd)"}

@app.post("/transactions", response_model=Transaction)
def create_transaction_endpoint(data: TransactionCreate):
    return create_transaction(data)