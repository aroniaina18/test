from dataclasses import dataclass


dataclass(frozen=True)
class EntrepriseProviderSignInDTO:

    email: str
    phone: tuple[int,...]
    password : str
    product_category: tuple[str,...]
    legal_name: str
    registered_office: str
    nif: str
    stat: str
    rep_last_name: str
    rep_first_name: str
    rep_cin_number: str
    company_description: str