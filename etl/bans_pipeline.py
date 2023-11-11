import pandas as pd
from src.data_parser_utils import create_bans_data
from database.connections.mongo_conn import client
from src.settings import Settings
from database.handlers.bans_handler import insert_bans_data

settings = Settings()
database = client[settings.mongo_database]
collection = database[settings.mongo_collection]
documents = collection.find()

for document in documents:
    parsed_dataframe = create_bans_data(document)
    insert_bans_data(parsed_dataframe)

client.close()
