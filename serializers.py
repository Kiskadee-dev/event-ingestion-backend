from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel


class PostEventIN(BaseModel):
    payload: dict[str, Any]
    event_meta: Optional[str] = None


class PostEventOUT(BaseModel):
    id: int
    status: str


class EventSerializer(BaseModel):
    id: int
    status: str
    payload: dict
    created_at: datetime
    idempotency_key: Optional[str] = None
    event_meta: Optional[dict] = None
