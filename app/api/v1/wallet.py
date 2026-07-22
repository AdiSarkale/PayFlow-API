from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession


from app.schemas.wallet import WalletResponse
from app.db.session import get_db
from app.dependencies.auth import get_current_user
from app.schemas.common import ApiResponse
from app.services.wallet_service import WalletService

router = APIRouter(prefix='/wallet', tags=['Wallet'])


@router.post('',response_model=ApiResponse[WalletResponse])
async def create_wallet(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
    ):

    wallet = await WalletService.create_wallet(db=db,user_id=current_user.id)

    return ApiResponse(
        success = True,
        message='Wallet Created Successfully',
        data=WalletResponse.model_validate(wallet)
        )


@router.get('/me',response_model=ApiResponse[WalletResponse])
async def get_wallet(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
    ):

    wallet = await WalletService.get_wallet_by_user(db,current_user.id)

    return ApiResponse(
        success=True,
        message='Wallet Fetched Successfully',
        data= WalletResponse.model_validate(wallet)
        )

@router.get('/{id}',response_model=ApiResponse[WalletResponse])
async def get_wallet_by_id(
    id: int,
    db: AsyncSession = Depends(get_db)
    ):

    wallet = await WalletService.get_by_id(db, id)

    return ApiResponse(
        success = True,
        message = 'Wallet Fetched Successfully',
        data= WalletResponse.model_validate(wallet)
        )

# @router.get('/',response_model=ApiResponse[WalletResponse])
# async def get_wallet_by_number(
#     wallet_id: str,
#     db: AsyncSession = Depends(get_db)
#     ):

#     wallet = await WalletService.get_by_number(db, wallet_id)

#     return ApiResponse(
#         success = True,
#         message = 'Wallet Fetched Successfully',
#         data= WalletResponse.model_validate(wallet)
#         )

@router.patch('/freeze/{id}',response_model=ApiResponse[WalletResponse])
async def freezing_wallet(db:AsyncSession = Depends(get_db),current_user = Depends(get_current_user)):
    wallet = await WalletService.freeze_wallet(db,current_user.id)

    return ApiResponse(
        success=True,
        message='Wallet Frozen',
        data=WalletResponse.model_validate(wallet)
        )

@router.patch('/close/{id}',response_model=ApiResponse[WalletResponse])
async def closed_wallet(db:AsyncSession = Depends(get_db),current_user = Depends(get_current_user)):
    wallet = await WalletService.close_wallet(db,current_user.id)

    return ApiResponse(
        success=True,
        message='Wallet Frozen',
        data=WalletResponse.model_validate(wallet)
        )

@router.patch('/activate/{id}',response_model=ApiResponse[WalletResponse])
async def activate_wallet(db:AsyncSession = Depends(get_db),current_user = Depends(get_current_user)):
    wallet = await WalletService.active_wallet(db,current_user.id)

    return ApiResponse(
        success=True,
        message='Wallet Frozen',
        data=WalletResponse.model_validate(wallet)
        )
