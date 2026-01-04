from typing import Annotated, Optional

from fastapi import APIRouter, Depends, Header, HTTPException, Query
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from config import get_expires_at
from database import get_db
from models import Event, IdempotencyKey
from serializers import EventSerializer, PostEventIN, PostEventOUT

router = APIRouter(
    prefix="/events",
    tags=["events"],
)


@router.get("/{event_id}")
async def get_event(event_id: int, db: Session = Depends(get_db)):
    event = db.get(Event, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found.")
    return event


@router.get("/")
async def list_events(
    db: Session = Depends(get_db),
    limit: int = Query(default=50, ge=1, le=1000),
    offset: int = Query(default=0, ge=0),
) -> list[EventSerializer]:
    events = (
        db.query(Event).order_by(Event.created_at.desc()).offset(offset).limit(limit)
    ).all()

    event_list: list[EventSerializer] = [
        EventSerializer(
            id=x.id,
            status=x.status,
            payload=x.payload,
            created_at=x.created_at,
            event_meta=x.event_meta,
        )
        for x in events
    ]
    return event_list


@router.post(
    "",
    response_model=PostEventOUT,
    status_code=201,
    responses={
        200: {"description": "Idempotent key already exists", "model": PostEventOUT},
        409: {"description": "Idempotency key has different payload"},
    },
)
async def post_event(
    data: PostEventIN,
    db: Session = Depends(get_db),
    idempotency_key: Annotated[
        Optional[str],
        Header(
            alias="Idempotency-Key",
            description="Optional idempotency key to prevent duplicate event ingestion",
        ),
    ] = None,
):
    try:
        event: Optional[Event] = None
        with db.begin():
            event = Event(
                payload=data.payload,
                event_meta=data.event_meta,
            )
            db.add(event)
            db.flush()
            if idempotency_key:
                idempotency_key_obj = IdempotencyKey(
                    key=idempotency_key,
                    scope="post.events",
                    event_id=event.id,
                    expires_at=get_expires_at(),
                )
                db.add(idempotency_key_obj)
        return JSONResponse(
            PostEventOUT(id=event.id, status=event.status).model_dump(), status_code=201
        )
    except IntegrityError:
        if not idempotency_key:
            raise HTTPException(status_code=409, detail="Duplicate event")

        existing = (
            db.query(IdempotencyKey)
            .filter(
                IdempotencyKey.key == idempotency_key,
                IdempotencyKey.scope == "post.events",
            )
            .first()
        )

        if existing is None:
            raise

        event = existing.event
        if event.payload != data.payload:
            raise HTTPException(
                status_code=409,
                detail="Idempotency key reused with different payload",
            )

        return JSONResponse(
            PostEventOUT(id=event.id, status=event.status).model_dump(), status_code=200
        )
