from fastapi import APIRouter, Depends, HTTPException

from src.application.use_cases.sign_up.confirm_account import ConfirmAccountUseCase
from src.application.use_cases.sign_up.confirm_email import ConfirmEmailUseCase
from src.application.use_cases.sign_up.send_mail_validation import SendMailValidation

from src.application.dtos.sign_up import (
    CollectorSignInDTO,
    EntrepriseProviderSignInDTO,
    IndividualProviderSignInDTO,
)

from src.application.dtos.sign_up.email_validation_dto import EmailValidationDTO

from src.application.exceptions import EmailAlreadyusedException
from src.application.exceptions.email_validation_exception import (
    ValidationCodeExpiredException,
    InvalidValidationCodeException,
    RevokedValidationCodeException,
)

router = APIRouter(prefix="/auth", tags=["Authentication"])


# -------------------------
# SEND VALIDATION CODE
# -------------------------
@router.post("/send-validation-code")
def send_validation_code(
    email: str,
    use_case: SendMailValidation = Depends(),
):
    try:
        use_case.execute(email)
        return {"message": "Validation code sent successfully"}

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/confirm-email")
def confirm_email(
    data: EmailValidationDTO,
    use_case: ConfirmEmailUseCase = Depends(),
):
    try:
        use_case.execute(data)
        return {"message": "Email successfully validated"}

    except ValidationCodeExpiredException as e:
        raise HTTPException(status_code=410, detail=str(e))

    except InvalidValidationCodeException as e:
        raise HTTPException(status_code=400, detail=str(e))

    except RevokedValidationCodeException as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/sign-up")
def sign_up(
    data: CollectorSignInDTO
    | EntrepriseProviderSignInDTO
    | IndividualProviderSignInDTO,
    use_case: ConfirmAccountUseCase = Depends(),
):
    try:
        use_case.execute(data)
        return {"message": "Account created successfully"}

    except EmailAlreadyusedException as e:
        raise HTTPException(status_code=409, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))