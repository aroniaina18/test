from dataclasses import dataclass
from uuid import UUID


from .base import UserBase
from ..value_objects import Rating
from .base import ProviderBase
from .collector import Collector
from ..exceptions import SameUserRoleEvaluationException

@dataclass
class Evaluation:
    id: UUID
    assessor :  UserBase
    assessee : UserBase
    rating : Rating
    review : str
    
    def __post_init__(self):
        if(self.is_provider(self.assessor) and self.is_provider(self.assessee)):
            raise SameUserRoleEvaluationException()
        
        elif(self.is_collector(self.assessor) and self.is_collector(self.assessee)):
            raise SameUserRoleEvaluationException()

    @staticmethod
    def is_provider(someone: UserBase) -> bool:
        return isinstance(someone,ProviderBase)
    
    @staticmethod
    def is_collector(someone: UserBase) -> bool:
        return isinstance(someone,Collector)