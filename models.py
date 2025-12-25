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




class BanRecords(Base):
    __tablename__ = 'ban_records'
    id = Column(Integer, primary_key=True, autoincrement=True )
    ip_hash = Column(String, primary_key=False )
    reason = Column(String, primary_key=False )
    expires_at_dt = Column(DateTime, primary_key=False )
    is_permanent = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Interests(Base):
    __tablename__ = 'interests'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    popularity_score = Column(Integer, primary_key=False )
    is_moderated = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class ChatLogs(Base):
    __tablename__ = 'chat_logs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    session_uuid = Column(String, primary_key=False )
    mode = Column(String, primary_key=False )
    messages_json = Column(String, primary_key=False )
    is_reported = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Reports(Base):
    __tablename__ = 'reports'
    id = Column(Integer, primary_key=True, autoincrement=True )
    chat_log_id = Column(Integer, primary_key=False )
    reporter_ip_hash = Column(String, primary_key=False )
    reason_code = Column(String, primary_key=False )
    is_resolved = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class ChatInterestTags(Base):
    __tablename__ = 'chat_interest_tags'
    chat_log_id = Column(Integer, primary_key=True )
    interest_id = Column(Integer, primary_key=True )
    created_at_dt = Column(DateTime, primary_key=False )


