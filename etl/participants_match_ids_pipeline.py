import pandas as pd
from src.utils import create_participants_ids_data
from database.connections.mongo_conn import client
from src.settings import Settings
from database.handlers.participants_match_ids_handler import (
    insert_participants_match_ids_data
    )

settings = Settings()
database = client[settings.mongo_database]
collection = database[settings.mongo_collection]
documents = collection.find()

for document in documents:
    dataframe_participants = create_participants_ids_data(document)
    insert_participants_match_ids_data(dataframe_participants)

client.close()
