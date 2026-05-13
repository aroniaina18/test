from dataclasses import dataclass

from ...value_objects import CinNumber, Nif, Stat


@dataclass
class EnterpriseAttributes:
    """Administrative attributes shared by enterprise-based roles."""

    legal_name: str
    registered_office: str
    nif: Nif
    stat: Stat
    rep_last_name: str
    rep_first_name: str
    rep_cin_number: CinNumber
    company_description: str
     


EnterpriseBase = EnterpriseAttributes
