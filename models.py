from sqlalchemy import (
    Boolean,
    Column,
    ForeignKey,
    Integer,
    String,
    DateTime,
    func,
    Enum,
)
from sqlalchemy.dialects.postgresql import JSONB
from database import Base
from enum import Enum as PythonEnum


class StatusTypes(str, PythonEnum):
    received = "received"
    validated = "validated"
    rejected = "rejected"
    archived = "archived"


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True)
    status: Column[StatusTypes] = Column(
        Enum(StatusTypes, name="event_status"),
        nullable=False,
        server_default=StatusTypes.received.value,
        index=True,
    )
    payload = Column(JSONB, nullable=False)
    event_meta = Column(JSONB, nullable=True)
    created_at = Column(
        DateTime(timezone=True), server_default=func.now(), nullable=False, index=True
    )
    idempotency_key = Column(String, nullable=True, unique=True, index=True)
