from uuid import uuid4

from ..dtos import CollectorSignInDTO
from ...domain.entities import Collector


class CollectorMapper:
    @staticmethod
    def from_dto_to_entity(collectorDto: CollectorSignInDTO) -> Collector:
        new_collector = Collector(
            id=uuid4(),
            email=collectorDto.email,
            phone=collectorDto.phone,
            password=collectorDto.password,
            score=None,
            product_category=collectorDto.product_category,
            legal_name=collectorDto.legal_name,
            registered_office=collectorDto.registered_office,
            nif=collectorDto.nif,
            stat=collectorDto.stat,
            rep_last_name=collectorDto.rep_last_name,
            rep_first_name=collectorDto.rep_first_name,
            rep_cin_number=collectorDto.rep_cin_number,
            company_description=collectorDto.company_description,
        )
        return new_collector
