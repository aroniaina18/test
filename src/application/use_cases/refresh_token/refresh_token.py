from uuid import uuid4

from ...interfaces import ITokenUnityOfWork, ITokenService
from ...dtos import TokenRefreshRequestInput, TokenOutput
from ...exceptions import InvalidTokenException, RevokedTokenException, ExpiredTokenException


class RefreshTokenUseCase:
    def __init__(
        self,
        unity_of_work: ITokenUnityOfWork,
        token_service: ITokenService 
    ) -> None:
        # Correction : Suppression de la virgule de tuple
        self.unity_of_work = unity_of_work
        self.token_service = token_service

    def execute(self, token: TokenRefreshRequestInput) -> TokenOutput:
        with self.unity_of_work as uow:
            refreshtoken = uow.token_repository.get_by_id(token.refresh_token)

            if refreshtoken is None: 
                raise InvalidTokenException()

            if refreshtoken.revoked:
                uow.token_repository.revok_all_family(family_id=refreshtoken.family_id)
                uow.commit()
                raise RevokedTokenException()
            
            if refreshtoken.is_expired:
                raise ExpiredTokenException()
            
            uow.token_repository.set_revoked_by_id(token.refresh_token)
            
            new_refresh_id = uuid4()
            uow.token_repository.save(
                id_user=refreshtoken.user_id, 
                family_id=refreshtoken.family_id,
                id=new_refresh_id
            )

            access_token = self.token_service.generate_token(user_id=refreshtoken.user_id)

            uow.commit()

            return TokenOutput(
                refresh_token=new_refresh_id,
                access_token=access_token
            )