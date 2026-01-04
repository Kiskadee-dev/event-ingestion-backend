
from fastapi import FastAPI
from redis import Redis

from config import get_redis_url
from routes.events import router as events_router

app = FastAPI()
redis = Redis.from_url(get_redis_url())

app.include_router(events_router)


@app.get("/")
async def root():
    return {"message": "Hello World"}
