# app/models.py
from datetime import date
from typing import List

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Float, Date, ForeignKey, Table, Column
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)


# Junction table for the many-to-many relationship
# between service tickets and mechanics.
service_mechanics = Table(
    "service_mechanics",
    Base.metadata,
    Column("service_ticket_id", ForeignKey("service_tickets.id"), primary_key=True),
    Column("mechanic_id", ForeignKey("mechanics.id"), primary_key=True),
)


class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    phone: Mapped[str] = mapped_column(String(20), nullable=True)

    # One customer can have many service tickets
    service_tickets: Mapped[List["ServiceTicket"]] = relationship(
        back_populates="customer"
    )


class Mechanic(Base):
    __tablename__ = "mechanics"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    phone: Mapped[str] = mapped_column(String(20), nullable=True)
    salary: Mapped[float] = mapped_column(Float, nullable=True)

    # A mechanic can work on many service tickets (many-to-many)
    service_tickets: Mapped[List["ServiceTicket"]] = relationship(
        secondary=service_mechanics, back_populates="mechanics"
    )


class ServiceTicket(Base):
    __tablename__ = "service_tickets"

    id: Mapped[int] = mapped_column(primary_key=True)
    VIN: Mapped[str] = mapped_column(String(17), nullable=False)
    service_date: Mapped[date] = mapped_column(Date, nullable=False)
    service_desc: Mapped[str] = mapped_column(String(500), nullable=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"), nullable=False)

    # Many tickets belong to one customer
    customer: Mapped["Customer"] = relationship(back_populates="service_tickets")

    # A ticket can have many mechanics (many-to-many).
    # This is the relationship attribute you append/remove mechanics on.
    mechanics: Mapped[List["Mechanic"]] = relationship(
        secondary=service_mechanics, back_populates="service_tickets"
    )
