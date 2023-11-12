from riotwatcher import LolWatcher
from src.settings import Settings
from database.connections.mongo_conn import client
from dagster import AssetIn, asset, get_dagster_logger, op
from database.handlers.bans_handler import insert_bans_data
from database.handlers.match_summary_handler import insert_match_summary_data
from database.handlers.participants_match_ids_handler import (
    insert_participants_match_ids_data
    )
from database.handlers.participants_match_summary_handler import (
    insert_participants_match_summary_data
    )
from database.handlers.teams_summary_handler import insert_teams_summary_data
from src.utils import date_unix_converter
from src.data_parser_utils import (
    create_bans_data,
    create_teams_summary_data,
    create_match_summary_data,
    create_participants_ids_data,
    create_participants_match_data
    )
import os


settings = Settings()
database = client[settings.mongo_database]
collection = database[settings.mongo_collection]
documents = collection.find()
lol_watcher = LolWatcher(settings.riot_key)
my_region = settings.region


@asset
def fetch_match_ids() -> list:
    """
    Fetches all match ids from a starting point.

    Args:
        start_time (str): Start point Datetime in
        epoch timestamp for data fetch.

    Returns:
        list: A list with match ids.
    """
    start_time = settings.start_time
    match_ids_list = []
    position = 0
    data_length = 1

    while data_length != 0:

        match_ids = lol_watcher.match.matchlist_by_puuid(
                region=my_region,
                puuid=settings.puuid,
                start=position,
                count=100,
                start_time=start_time
            )

        match_ids_list = match_ids_list + match_ids
        position += 100
        data_length = len(match_ids)

    return match_ids_list


@asset
def fetch_match_data(fetch_match_ids: list) -> list:
    """
    Fetches all match data from a list of match ids.

    Args:
        match_ids_list (list): List of match ids.

    Returns:
        list: List of JSON containing matches summary.
    """

    match_id_finished_list = []
    match_fetched_list = []
    for match in fetch_match_ids:
        logger = get_dagster_logger()
        logger.info("Requesting Data from Match ID: %s", match)
        match_json = lol_watcher.match.by_id(
            region=my_region,
            match_id=match
            )
        match_id_finished_list.append(match)

        if match_json["info"]["gameMode"] == "CLASSIC":
            match_fetched_list.append(match_json)

    return match_fetched_list


@asset
def insert_match_data(fetch_match_data: list) -> dict:
    logger = get_dagster_logger()
    """
    Insert all matches JSON data from a list to a MongoDB database collection.

    Args:
        match_list (list): List of JSON.
    """

    for match in fetch_match_data:
        collection.insert_one(match)
    logger.info("Inserting Data from JSON: FINISHED")

    return {"status_code": 200}


@asset
def create_bans_table_data(insert_match_data) -> list:
    data_list = []
    for document in documents:
        parsed_dataframe = create_bans_data(document)
        data_list.append(parsed_dataframe)

    if insert_match_data:
        print(" ")

    return data_list


@asset
def insert_bans_table_data(create_bans_table_data) -> dict:
    for match in create_bans_table_data:
        insert_bans_data(match)
    
    return {"status_code": 200}


@asset
def create_match_summary_table_data(insert_match_data) -> list:
    data_list = []
    for document in documents:
        parsed_dataframe = create_match_summary_data(document)
        data_list.append(parsed_dataframe)

    if insert_match_data:
        print(" ")

    return data_list

@asset
def insert_match_summary_table_data(
    create_match_summary_table_data: list
) -> dict:
    for match in create_match_summary_table_data:
        insert_match_summary_data(match)
        
    return {"status_code": 200}

@asset
def create_participants_ids_table_data(insert_match_data) -> list:
    data_list = []
    for document in documents:
        parsed_dataframe = create_participants_ids_data(document)
        data_list.append(parsed_dataframe)

    if insert_match_data:
        print(" ")

    return data_list


@asset
def insert_participants_ids_table_data(
    create_participants_ids_table_data: list
) -> dict:
    for match in create_participants_ids_table_data:
        insert_participants_match_ids_data(match)
    
    return {"status_code": 200}

@asset
def create_participants_summary_table_data(insert_match_data) -> list:
    data_list = []
    for document in documents:
        parsed_dataframe = create_participants_match_data(document)
        data_list.append(parsed_dataframe)

    if insert_match_data:
        print(" ")

    return data_list


@asset
def insert_participants_summary_table_data(
    create_participants_summary_table_data: list
) -> dict:
    for match in create_participants_summary_table_data:
        insert_participants_match_summary_data(match)
    
    return {"status_code": 200}


@asset
def create_team_summary_table_data(insert_match_data) -> list:
    data_list = []
    for document in documents:
        parsed_dataframe = create_teams_summary_data(document)
        data_list.append(parsed_dataframe)

    if insert_match_data:
        print(" ")

    return data_list

@asset
def insert_team_summary_table_data(
    create_team_summary_table_data: list
) -> dict:
    for match in create_team_summary_table_data:
        insert_teams_summary_data(match)

    return {"status_code": 200}


@asset
def close_connection(
    insert_bans_table_data: dict,
    insert_match_summary_table_data: dict,
    insert_participants_ids_table_data: dict,
    insert_participants_summary_table_data: dict,
    insert_team_summary_table_data: dict
):
    __all__ = [
        insert_bans_table_data,
        insert_match_summary_table_data,
        insert_participants_ids_table_data,
        insert_participants_summary_table_data,
        insert_team_summary_table_data
        ]

    if __all__:
        print(" ")

    client.close()
