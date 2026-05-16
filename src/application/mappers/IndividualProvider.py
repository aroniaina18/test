from uuid import uuid4

from ..dtos import IndividualProviderSignInDTO
from ...domain.entities import IndividualProvider


class IndividualProviderMapper:
    @staticmethod
    def from_dto_to_entity(
        individualProviderDto: IndividualProviderSignInDTO,
    ) -> IndividualProvider:
        new_individual_provider = IndividualProvider(
            id=uuid4(),
            email=individualProviderDto.email,
            phone=individualProviderDto.phone,
            password=individualProviderDto.password,
            score=individualProviderDto.score,
            product_category=individualProviderDto.product_category,
            last_name=individualProviderDto.last_name,
            first_name=individualProviderDto.first_name,
            cin_number=individualProviderDto.cin_number,
            address=individualProviderDto.address,
            description=individualProviderDto.description,
        )
        return new_individual_provider
