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


DATABASE_URL = get_url()
