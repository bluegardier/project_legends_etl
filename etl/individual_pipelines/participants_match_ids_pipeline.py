import pandas as pd
from src.data_parser_utils import create_participants_ids_data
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
    parsed_dataframe = create_participants_ids_data(document)
    insert_participants_match_ids_data(parsed_dataframe)

client.close()
