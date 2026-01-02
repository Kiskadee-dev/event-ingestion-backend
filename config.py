from os import getenv

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = getenv(
    "DB_URL", "postgresql://postgres:123456@localhost:5432/EventIngestion"
)
