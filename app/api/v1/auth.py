from fastapi import APIRouter,Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.auth import RegisterRequest, UserResponse
from app.services.auth_service import AuthService
from app.schemas.common import ApiResponse

router = APIRouter(prefix='/auth',tags=['Authentication'])

@router.post('/register',response_model=UserResponse)
async def register(
    data: RegisterRequest,
    db: AsyncSession = Depends(get_db)
    ):
       return await AuthService.create_user(db,data)

