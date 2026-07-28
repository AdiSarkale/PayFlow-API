from fastapi import APIRouter,Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.auth import RegisterRequest, UserResponse, LoginRequest, LoginResponse, AuthLoginRequst
from app.services.auth_service import AuthService
from app.schemas.common import ApiResponse
from app.dependencies.auth import get_current_user

from app.dependencies.auth import oauth2_scheme

router = APIRouter(prefix='/auth',tags=['Authentication'])

@router.post('/register',response_model=ApiResponse[UserResponse])
async def register(
    data: RegisterRequest,
    db: AsyncSession = Depends(get_db)
    # idem_key: Header()
    ):
       return await AuthService.create_user(db,data)


@router.post('/login',response_model=ApiResponse[LoginResponse])
async def login(
    data: LoginRequest,
    db: AsyncSession = Depends(get_db)
    ):

    result = await AuthService.login(db,data)

    return ApiResponse(success=True, message='Successful Login',  data=result)

@router.post('/authorize',response_model=LoginResponse)
async def login(
    db: AsyncSession = Depends(get_db),
    formdata: OAuth2PasswordRequestForm = Depends()
    ):

    data = LoginRequest(email = formdata.username,
    password = formdata.password)

    result = await AuthService.login(db,data)
    print(result)

    return result

@router.get('/me',response_model=ApiResponse[UserResponse])
async def me(
    current_user = Depends(get_current_user)
    ):

    return ApiResponse(success=True, message='User Data Fetched', data=current_user)


@router.post('/logout', response_model=ApiResponse)
async def logout(token: str = Depends(oauth2_scheme)):

    response = await AuthService.logout(token)

    if response:
        return ApiResponse(success=True,message='Logout Successfull', data=None)

    return ApiResponse(success=False, message='Logout Unsuccessfull', data=None)


