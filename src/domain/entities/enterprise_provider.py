from dataclasses import dataclass

from .attributes import EnterpriseAttributes
from .base import ProviderBase


@dataclass
class EnterpriseProvider(ProviderBase, EnterpriseAttributes):
    """Provider category backed by enterprise administrative attributes."""

    pass
