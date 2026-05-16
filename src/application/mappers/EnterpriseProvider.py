from uuid import uuid4

from ..dtos import EntrepriseProviderSignInDTO
from ...domain.entities import EnterpriseProvider


class EnterpriseProviderMapper:
    @staticmethod
    def from_dto_to_entity(
        enterpriseProviderDto: EntrepriseProviderSignInDTO,
    ) -> EnterpriseProvider:
        new_enterprise_provider = EnterpriseProvider(
            id=uuid4(),
            email=enterpriseProviderDto.email,
            phone=enterpriseProviderDto.phone,
            password=enterpriseProviderDto.password,
            score=None,
            product_category=enterpriseProviderDto.product_category,
            legal_name=enterpriseProviderDto.legal_name,
            registered_office=enterpriseProviderDto.registered_office,
            nif=enterpriseProviderDto.nif,
            stat=enterpriseProviderDto.stat,
            rep_last_name=enterpriseProviderDto.rep_last_name,
            rep_first_name=enterpriseProviderDto.rep_first_name,
            rep_cin_number=enterpriseProviderDto.rep_cin_number,
            company_description=enterpriseProviderDto.company_description,
        )
        return new_enterprise_provider
