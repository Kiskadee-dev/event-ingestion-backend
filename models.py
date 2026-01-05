from datetime import datetime
from enum import Enum as PythonEnum
from typing import Optional

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, String, func, null
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class StatusTypes(str, PythonEnum):
    received = "received"
    validated = "validated"
    rejected = "rejected"
    archived = "archived"


class Event(Base):
    __tablename__ = "events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    status: Mapped[StatusTypes] = mapped_column(
        Enum(StatusTypes, name="event_status"),
        nullable=False,
        server_default=StatusTypes.received.value,
        index=True,
    )
    payload: Mapped[dict] = mapped_column(JSONB, nullable=False)
    event_meta: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False, index=True
    )
    error_reason: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    processed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    idempotency_keys = relationship(
        "IdempotencyKey", back_populates="event", cascade="all, delete-orphan"
    )


class IdempotencyKey(Base):
    __tablename__ = "idempotency_keys"
    key: Mapped[str] = mapped_column(String, primary_key=True)
    scope: Mapped[str] = mapped_column(String, primary_key=True)
    event_id: Mapped[int] = mapped_column(ForeignKey("events.id", ondelete="CASCADE"))
    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, index=True
    )
    event = relationship("Event", back_populates="idempotency_keys")
