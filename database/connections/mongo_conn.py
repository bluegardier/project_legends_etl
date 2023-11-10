from pymongo import MongoClient
from src.settings import Settings

settings = Settings()

client = MongoClient(
    host=settings.mongo_host,
    port=settings.mongo_port,
    username=settings.mongo_user,
    password=settings.mongo_password
    )
