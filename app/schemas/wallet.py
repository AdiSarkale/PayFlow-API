from decimal import Decimal
from datetime import datetime
from pydantic import ConfigDict, BaseModel


from app.models.Enums import (WalletStatus, Currency)


class WalletResponse(BaseModel):

    id: int
    wallet_number: str
    balance: Decimal
    currency: Currency
    status: WalletStatus
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


