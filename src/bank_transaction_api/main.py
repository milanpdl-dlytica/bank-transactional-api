import csv
from pathlib import Path

from fastapi import FastAPI, HTTPException

from bank_transaction_api.schemas import (
    Transaction,
    TransactionCreate,
)
from bank_transaction_api.services import create_transaction

app = FastAPI(title="Bank Transaction API")

# Project root / datasets  (main.py lives in src/bank_transaction_api/)
DATASETS_DIR = Path(__file__).resolve().parents[2] / "datasets"


def read_csv(filename: str) -> list[dict[str, str]]:
    """Read a CSV from the datasets folder and return its rows as dicts."""
    path = DATASETS_DIR / filename
    if not path.exists():
        raise HTTPException(status_code=404, detail=f"{filename} not found")
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))



@app.get("/health")
def health_check():
    return {"status": "healthy"}
@app.get("/")
def root():
    return {"message": "Welcome to the Bank Transaction API! (This was generated with cicd)"}

@app.post("/transactions", response_model=Transaction)
def create_transaction_endpoint(data: TransactionCreate):
    return create_transaction(data)



@app.get("/customers")
def get_customers():
    return read_csv("customers.csv")


@app.get("/orders")
def get_orders():
    return read_csv("orders.csv")


@app.get("/order-items")
def get_order_items():
    return read_csv("order_items.csv")


@app.get("/products")
def get_products():
    return read_csv("products.csv")
