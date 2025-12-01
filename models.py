from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    full_name = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Events(Base):
    __tablename__ = 'events'
    id = Column(Integer, primary_key=True, autoincrement=True )
    owner_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    date_start = Column(DateTime, primary_key=False )
    location = Column(String, primary_key=False )
    budget_total = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class EventCollaborators(Base):
    __tablename__ = 'event_collaborators'
    event_id = Column(Integer, primary_key=True )
    user_id = Column(Integer, primary_key=True )
    role = Column(String, primary_key=False )
    invited_at = Column(DateTime, primary_key=False )


class Guests(Base):
    __tablename__ = 'guests'
    id = Column(Integer, primary_key=True, autoincrement=True )
    event_id = Column(Integer, primary_key=False )
    full_name = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    rsvp_status = Column(String, primary_key=False )
    dietary_restrictions = Column(String, primary_key=False )
    plus_one_count = Column(Integer, primary_key=False )
    is_family = Column(Integer, primary_key=False )


class Tasks(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True, autoincrement=True )
    event_id = Column(Integer, primary_key=False )
    assigned_user_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    due_date = Column(DateTime, primary_key=False )
    status = Column(String, primary_key=False )
    priority = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Vendors(Base):
    __tablename__ = 'vendors'
    id = Column(Integer, primary_key=True, autoincrement=True )
    event_id = Column(Integer, primary_key=False )
    company_name = Column(String, primary_key=False )
    contact_name = Column(String, primary_key=False )
    service_type = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    phone = Column(String, primary_key=False )
    contract_url = Column(String, primary_key=False )


class BudgetItems(Base):
    __tablename__ = 'budget_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    event_id = Column(Integer, primary_key=False )
    vendor_id = Column(Integer, primary_key=False )
    category = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    estimated_cost = Column(Float, primary_key=False )
    actual_cost = Column(Float, primary_key=False )
    is_paid = Column(Integer, primary_key=False )


