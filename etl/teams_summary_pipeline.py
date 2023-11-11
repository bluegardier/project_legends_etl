import pandas as pd
from src.data_parser_utils import create_teams_summary_data
from database.connections.mongo_conn import client
from src.settings import Settings
from database.handlers.teams_summary_handler import insert_teams_summary_data

settings = Settings()
database = client[settings.mongo_database]
collection = database[settings.mongo_collection]
documents = collection.find()

for document in documents:
    parsed_dataframe = create_teams_summary_data(document)
    insert_teams_summary_data(parsed_dataframe)

client.close()
