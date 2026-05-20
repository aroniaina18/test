from ...interfaces import IUserUOW
from ...services import IPasswordHasher
from ...exceptions import EmailAlreadyusedException
from ...dtos import (
    CollectorSignInDTO,
    EntrepriseProviderSignInDTO,
    IndividualProviderSignInDTO
)

class ConfirmAccountUseCase:
    def __init__(
        self,
        user_uow: IUserUOW,
        password_hasher: IPasswordHasher
    ) -> None:
        self.user_uow = user_uow
        self.password_hasher = password_hasher

    def execute(
        self,
        userData: CollectorSignInDTO | EntrepriseProviderSignInDTO | IndividualProviderSignInDTO 
    ) -> None:
        
        if self.user_uow.user_repository.read_user_by_email(userData.email):
            raise EmailAlreadyusedException()
        
        hashed_password = self.password_hasher.hash_password(userData.password)

        with self.user_uow as uow:
            uow.registration_repository.delete_registration_duplication(userData.email)
            
            if isinstance(userData, EntrepriseProviderSignInDTO):
                uow.registration_repository.save_entreprise_registration(
                    email=userData.email,
                    password=hashed_password,
                    phone=userData.phone,
                    product_category=userData.product_category,
                    legal_name=userData.legal_name,
                    registered_office=userData.registered_office,
                    nif=userData.nif,
                    stat=userData.stat,
                    rep_last_name=userData.rep_last_name,
                    rep_first_name=userData.rep_first_name,
                    rep_cin_number=userData.rep_cin_number,
                    company_description=userData.company_description
                )
                
            elif isinstance(userData, CollectorSignInDTO):
                uow.registration_repository.save_collector_registration(
                    email=userData.email,
                    password=hashed_password,
                    phone=userData.phone,
                    product_category=userData.product_category,
                    legal_name=userData.legal_name,
                    registered_office=userData.registered_office,
                    nif=userData.nif,
                    stat=userData.stat,
                    rep_last_name=userData.rep_last_name,
                    rep_first_name=userData.rep_first_name,
                    rep_cin_number=userData.rep_cin_number,
                    company_description=userData.company_description
                )
                
            elif isinstance(userData, IndividualProviderSignInDTO):
                uow.registration_repository.save_individual_registration(
                    email=userData.email,
                    password=hashed_password,
                    phone=userData.phone,
                    product_category=userData.product_category,
                    last_name=userData.last_name,
                    first_name=userData.first_name,
                    cin_number=userData.cin_number,
                    address=userData.address,
                    description=userData.description
                )
            else:
                raise ValueError("Type de DTO non reconnu pour l'inscription.")

            uow.commit()