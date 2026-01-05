from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel
from models import StatusTypes


class PostEventIN(BaseModel):
    payload: dict[str, Any]
    event_meta: Optional[dict] = None


class PostEventOUT(BaseModel):
    id: int
    status: str


class EventSerializer(BaseModel):
    id: int
    status: str
    payload: dict
    created_at: datetime
    event_meta: Optional[dict] = None
    error_reason: Optional[dict] = None
    processed_at: Optional[datetime] = None


class PatchEventIN(BaseModel):
    status: Optional[StatusTypes] = None
    event_meta: Optional[dict] = None
    error_reason: Optional[dict] = None
    processed_at: Optional[datetime] = None
