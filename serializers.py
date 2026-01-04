from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel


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
