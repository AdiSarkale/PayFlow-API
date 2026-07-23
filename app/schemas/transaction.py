from pydantic import BaseModel, ConfigDict, Field
from decimal import Decimal
from datetime import datetime

from app.models.Enums import TransactionStatus, TransactionTypes, Currency


class TransferRequest(BaseModel):
    receiver_wallet_number : str = Field(min_length=10, max_length=30,description='Receiver Wallet Number')
    amount : Decimal = Field(gt=0,decimal_places=2,description='Transfer Amount')
    description: str = Field(default=None,max_length=255)



class TransactionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    reference: str

    receiver_wallet_number: str
    sender_wallet_number: str


    amount: Decimal
    currency: Currency

    type: TransactionTypes
    status: TransactionStatus

    description: str

    created_at: datetime
    updated_at: datetime



class TransferResponse(BaseModel):
    transaction: TransactionResponse
