# src/infrastructure/persistence/models/mixins.py

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

class EnterpriseAttributesMixin:
    """
    SQLAlchemy Mixin to share enterprise administrative columns
    between different models (like EnterpriseProvider and Collector).
    """
    legal_name: Mapped[str] = mapped_column(String(255), nullable=False)
    registered_office: Mapped[str] = mapped_column(String(255), nullable=False)
    
    nif: Mapped[str] = mapped_column(String(50), nullable=False)
    stat: Mapped[str] = mapped_column(String(50), nullable=False)
 
    rep_last_name: Mapped[str] = mapped_column(String(100), nullable=False)
    rep_first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    rep_cin_number: Mapped[str] = mapped_column(String(50), nullable=False,unique=True)
    
    company_description: Mapped[str] = mapped_column(String(1000), nullable=False)