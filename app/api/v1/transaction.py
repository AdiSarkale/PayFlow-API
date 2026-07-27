from fastapi import Depends, HTTPException, status, APIRouter, Header
from sqlalchemy.ext.asyncio import AsyncSession


from app.db.session import get_db
from app.schemas.transaction import TransactionResponse, TransferResponse, TransferRequest

from app.services.transaction_service import TransactionService
from app.repositories.transaction_repo import TransactionRepository
from app.repositories.wallet_repository import WalletRepository
from app.services.wallet_service import WalletService
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.common import ApiResponse
from app.core.exceptions import NoSuchTransaction, NoTransactionsFoundException


router = APIRouter(prefix='/transactions', tags=['Transactions'])


@router.post('/transfer', response_model=ApiResponse[TransferResponse])
async def transfer_money(
    request: TransferRequest,
    idempotency_key =Header(...,alias='Idempotency-Key'),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
    ):

    sender_wallet = await WalletService.get_wallet_by_user(db,current_user.id)

    try:
        transactions = await TransactionService.transfer_money(
            db,
            idempotency_key=idempotency_key,
            sender_wallet=sender_wallet,
            receiver_wallet_number= request.receiver_wallet_number,
            amount = request.amount,
            description = request.description
            )
    except  Exception as e:
        return ApiResponse(success=False,message=str(e),data=None)

    return ApiResponse(success=True, message='Transfer Completed Successfully', data=TransferResponse(transaction = TransactionResponse.model_validate(transactions)))



@router.get('/history', response_model=ApiResponse[list[TransactionResponse]])
async def get_history(
    limit: int = 20,
    offset: int = 0,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
    ):
    try:
        wallet = await WalletService.get_wallet_by_user(db, current_user.id)

        print("THIS IS THE WALLET NUNBER: ",wallet.wallet_number)

        transactions = await TransactionRepository.get_wallet_transactions(
            db=db,
            wallet_number= wallet.wallet_number,
            limit=limit,
            offset=offset)

        if not transactions:
            raise NoTransactionsFoundException()

        responses = [TransactionResponse.model_validate(transaction) for transaction in transactions]

        return ApiResponse(success=True, message='Transactions fetched', data=responses)
    except Exception as e:
        return ApiResponse(success=False, message=str(e), data=None)


@router.get('/{reference}',response_model=ApiResponse[TransactionResponse])
async def get_transaction(
    reference: str,
    db: AsyncSession = Depends(get_db)
    ):
    try:
        transaction = await TransactionRepository.get_by_reference(db,reference_number=reference)

        if not transaction:
            raise NoSuchTransaction()

        return ApiResponse(success=True, message='Transaction Fetched',data=TransactionResponse.model_validate(transaction))
    except Exception as e:
        return ApiResponse(success=False, message=str(e),data=None)



