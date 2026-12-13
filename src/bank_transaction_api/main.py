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
def love_poem():
    return {
        "to": "Aashna ❤️",
        "poem": """
Aashna, timro muskan kati pyaro lagchha,
Timilai herda yo mutu kina harauchha.
Asha malai pani parcha timro saath pauna,
Timro najik basera harek pal bitauna.

Timro haso ma mero khusi lukeko chha,
Timro yaad ma yo mutu aljheko chha.
Timi sangai huda samaya rokkiyos jasto,
Timro maya pauna man lagchha sadhai yastai.

Timro aankhama sapana sajhauna man chha,
Timro haat samai jiwan bitauna man chha.
Kati maya garchhu bhanera kasari bhanu,
Timro lagi harek din naya kavita lekhnu.

Sadhai hasirahanu, khusi rahanu Aashna,
Timro khusi nai mero sano kamana.

Timro pagal premi,
Ananta ❤️
""",
        "from": "Ananta"
    }
    
@app.post("/transactions", response_model=Transaction)
def create_transaction_endpoint(data: TransactionCreate):
    return create_transaction(data)