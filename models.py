from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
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




class LibraryBooks(Base):
    __tablename__ = "library_books"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String)
    author = Column(String)
    isbn = Column(String, nullable=True)
    genre = Column(String, nullable=True)
    publisher = Column(String, nullable=True)
    published_year = Column(Integer, nullable=True)
    total_copies = Column(Integer, nullable=True)
    available_copies = Column(Integer, nullable=True)
    cover_image_url = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class LibraryLoans(Base):
    __tablename__ = "library_loans"

    id = Column(Integer, primary_key=True, autoincrement=True)
    book_id = Column(Integer, nullable=True)
    member_id = Column(Integer, nullable=True)
    issued_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    due_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    returned_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    loan_status = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class LibraryMembers(Base):
    __tablename__ = "library_members"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    full_name = Column(String)
    email = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    member_code = Column(String, nullable=True)
    membership_status = Column(String, nullable=True)
    joined_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


