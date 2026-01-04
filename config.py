from datetime import datetime, timedelta
from os import getenv

from dotenv import load_dotenv

load_dotenv()


def get_url() -> str:
    return "postgresql://{username}:{password}@{address}:{port}/{dbname}".format(
        username=getenv("POSTGRES_USER"),
        password=getenv("POSTGRES_PW"),
        address=getenv("POSTGRES_ADDRESS", "localhost"),
        port=getenv("POSTGRES_PORT", 5432),
        dbname=getenv("POSTGRES_DB"),
    )


def get_redis_url() -> str:
    return "redis://{address}".format(address=getenv("REDIS_ADDRESS", "localhost"))


def get_timedelta() -> timedelta:
    delta = int(getenv("EXPIRATION_MINUTES", "360"))
    return timedelta(minutes=delta)


def get_expires_at() -> datetime:
    return datetime.now() + get_timedelta()


DATABASE_URL = get_url()
