from abc import ABC, abstractmethod


from ....domain.value_objects import Email

class IRegistrationRepository(ABC):
    @abstractmethod
    def delete_registration_duplication(self, email: Email) -> None:
        pass

    @abstractmethod
    def save_entreprise_registration(self, email: str, password: str, phone: tuple[int, ...], product_category: tuple[str, ...], legal_name: str, registered_office: str, nif: str, stat: str, rep_last_name: str, rep_first_name: str, rep_cin_number: str, company_description: str) -> None:
        pass

    @abstractmethod
    def save_collector_registration(self, email: str, password: str, phone: tuple[int, ...], product_category: tuple[str, ...], legal_name: str, registered_office: str, nif: str, stat: str, rep_last_name: str, rep_first_name: str, rep_cin_number: str, company_description: str) -> None:
        pass

    @abstractmethod
    def save_individual_registration(self, email: str, password: str, phone: tuple[int, ...], product_category: tuple[str, ...], last_name: str, first_name: str, cin_number: str, address: str, description: str) -> None:
        pass