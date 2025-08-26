from pydantic import BaseModel
from typing import List, Optional

# Bank Server Request and Response Schemas

class RequestHeaderDTO(BaseModel):
    hCookie: str
    hRequestId: str
    hDeviceId: str
    hSessionId: str

class BankTransactionRequest(BaseModel):
    accountNumber: str
    numberOfTransactions: str
    transactionType: str
    requestHeaderDTO: RequestHeaderDTO

class AccountTransaction(BaseModel):
    transactionAmount: str
    transactionDate: str
    transactionType: str
    transactionDesc: str
    currencyName: str

class BankData(BaseModel):
    accountTransaction: List[AccountTransaction]

class BankResult(BaseModel):
    resultCode: str
    resultDes: str

class BankTransactionResponse(BaseModel):
    data: BankData
    result: BankResult

# Frontend Response Schemas

class Account(BaseModel):
    number: str
    balance: float
    type: str

class Transaction(BaseModel):
    id: int
    name: str
    amount: float
    category: str
    date: str

class SpendCategory(BaseModel):
    category: str
    color: str
    transactionsCount: int
    amount: float
    percent: float

class SpendTrend(BaseModel):
    value: float
    label: str

class PieData(BaseModel):
    value: int
    color: str
    gradientCenterColor: str
    category: str
    focused: bool

class AnalysisResponse(BaseModel):
    account: Account
    transactions: List[Transaction]
    spendCategories: List[SpendCategory]
    spendTrends: List[SpendTrend]
    pieData: List[PieData]