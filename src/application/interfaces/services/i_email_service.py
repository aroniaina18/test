from abc import ABC, abstractmethod
from pydantic import EmailStr

class IMailService(ABC):

    @abstractmethod
    def send_email_validation(self, email: EmailStr,code: str) -> None:
        pass
