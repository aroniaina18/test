from abc import ABC, abstractmethod
from pydantic import EmailStr
from uuid import UUID
from typing import Union


class IUserRepository(ABC):

    @abstractmethod
    def read_user_by_email(self, email: EmailStr) -> Union[UUID, None]:
        pass

    @abstractmethod
    def save_user(self, email: EmailStr) -> None:
        pass

