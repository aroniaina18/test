from dataclasses import dataclass

@dataclass(frozen=True)
class EmailValidationDTO:
    email: str
    code: str