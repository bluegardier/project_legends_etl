import pandas as pd
from src.data_parser_utils import create_champions_data
from database.connections.postgres_conn import engine
from database.connections.riot_conn import lol_watcher
from src.settings import Settings
from database.handlers.champions_handler import insert_champions_data

settings = Settings()

champions = lol_watcher.data_dragon.champions(version=settings.data_dragon_version)

parsed_dataframe = create_champions_data(champions)
insert_champions_data(parsed_dataframe)
