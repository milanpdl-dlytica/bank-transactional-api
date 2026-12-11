#
from bank_transaction_api.schemas import TransactionCreate
from bank_transaction_api.services import create_transaction


def test_create_transaction():
    transaction_data = TransactionCreate(
        amount=1500,
        currency="NPR",
        sender="ACC001",
        receiver="ACC002",
    )

    transaction = create_transaction(transaction_data)

    assert transaction.id is not None
    assert transaction.amount == 1500
    assert transaction.currency == "NPR"
    assert transaction.sender == "ACC001"
    assert transaction.receiver == "ACC002"

import pytest
from pydantic import ValidationError


def test_transaction_rejects_negative_amount():
    with pytest.raises(ValidationError):
        TransactionCreate(
            amount=-100,
            currency="NPR",
            sender="ACC001",
            receiver="ACC002",
        )