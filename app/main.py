from fastapi import FastAPI, Depends, Header
from typing import Optional

from . import schemas
from . import services

app = FastAPI()

async def get_account_number_from_session(x_account_number: Optional[str] = Header(None)):
    """
    A dependency to simulate getting the account number from the session.
    In a real application, you might decode a JWT token or look up a session ID.
    """
    if x_account_number:
        return x_account_number
    # For demonstration, we'll fall back to a dummy account number
    return "XX 5008"

@app.post("/analysis/", response_model=schemas.AnalysisResponse)
async def get_transaction_analysis(account_number: str = Depends(get_account_number_from_session)):
    """
    This endpoint retrieves transaction data from a bank, processes it, and
    returns a detailed analysis.
    """
    bank_data = await services.get_bank_transactions(account_number)
    processed_data = services.process_bank_transactions(bank_data, account_number)
    return processed_data