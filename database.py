import os
from urllib.parse import urlparse

from dotenv import load_dotenv
from pymongo import MongoClient

# Ensure .env is loaded even if this module is imported early.
load_dotenv()


def _get_mongo_uri() -> str:
    return os.getenv("MONGO_URI", "mongodb://localhost:27017/")


def _db_name_from_uri(uri: str) -> str:
    try:
        parsed = urlparse(uri)
        # Example: mongodb://localhost:27017/myDatabase -> path == '/myDatabase'
        path = (parsed.path or "").strip("/")
        if path:
            return path
    except Exception:
        pass
    return ""


def _get_db_name() -> str:
    explicit = (os.getenv("MONGO_DB_NAME") or "").strip()
    if explicit:
        return explicit
    from_uri = _db_name_from_uri(_get_mongo_uri())
    return from_uri or "farmer_assist_db"


def get_client() -> MongoClient:
    return MongoClient(_get_mongo_uri())


mongo_client = get_client()
db = mongo_client[_get_db_name()]
users_collection = db["users"]
