from fastapi import APIRouter, Depends, HTTPException

from src.application.use_cases.sign_in.user_authentification import UserLogin

from src.application.dtos.sign_in.user_login_dto import (
    UserLoginDTO,
    TokenOutput,
)

from src.application.exceptions import (
    UserNotFoundException,
    InvalidPasswordException,
)

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/sign-in", response_model=TokenOutput)
def sign_in(
    data: UserLoginDTO,
    use_case: UserLogin = Depends(),
):
    try:
        return use_case.execute(data)

    except UserNotFoundException as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )

    except InvalidPasswordException as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )