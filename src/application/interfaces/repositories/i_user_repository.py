from abc import ABC, abstractmethod
from uuid import UUID

from ....domain.value_objects import Email
from ....domain.entities import UserBase    

class IUserRepository(ABC):

    @abstractmethod
    def get_by_id(self, user_id: UUID) -> UserBase | None:
        pass

    @abstractmethod
    def read_user_by_email(self, email:Email ) -> UserBase | None:
        pass

    @abstractmethod
    def save_user_by_email(self, email: Email) -> UserBase:
        pass



