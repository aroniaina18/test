from abc import ABC, abstractmethod


from ....domain.value_objects import Email

class IRegistrationRepository(ABC):

    @abstractmethod
    def delete_registration_duplication(self, email: Email) -> None:
        pass

    @abstractmethod
    def save_registration(self, email: Email) -> None:
        pass
