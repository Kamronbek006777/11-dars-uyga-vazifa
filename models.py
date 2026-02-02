from typing import Optional
from sqlalchemy import String,ForeignKey
from sqlalchemy.orm import Mapped,mapped_column,relationship

from database import Base

class Company(Base):
    __tablename__ = "companies"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    info: Mapped[str] = mapped_column(String(40))
    address: Mapped[str] = mapped_column(String(50))
    phone: Mapped[str] = mapped_column(String(13))
    buildings: Mapped[list["Building"]] = relationship(back_populates="company")


class Building(Base):
    __tablename__ = "buildings"    
    id: Mapped[int] = mapped_column(primary_key=True)
    address: Mapped[str] = mapped_column(String(50))
    company_id: Mapped[int] = mapped_column(ForeignKey("companies.id"))
    image: Mapped[Optional[str]] = mapped_column(nullable=True)
    sertificate: Mapped[Optional[str]] = mapped_column(nullable=True)

    company: Mapped["Company"] = relationship(back_populates="buildings")
