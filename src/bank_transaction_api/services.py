from uuid import uuid4

from bank_transaction_api.schemas import (
    Transaction,
    TransactionCreate,
)


def create_transaction(data: TransactionCreate) -> Transaction:
    return Transaction(
        id=str(uuid4()),
        **data.model_dump(),
    )