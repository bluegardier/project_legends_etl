import pandas as pd
from src.utils import create_participants_ids_data
from database.connections.mongo_conn import client
from src.settings import Settings
from database.handlers.match_summary_handler import insert_match_summary_data

settings = Settings()
database = client[settings.mongo_database]
collection = database[settings.mongo_collection]
documents = collection.find()

for document in documents:
    dataframe_participants = create_participants_ids_data(document)
    insert_match_summary_data(dataframe_participants)

client.close()
