from dataclasses import dataclass

@dataclass(frozen=True)
class IndividualProviderSignInDTO:
    email: str
    phone: tuple[int, ...]
    password : str
    product_category: tuple[str, ...]
    last_name: str
    first_name: str
    cin_number: str
    address: str
    description: str