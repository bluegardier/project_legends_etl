from riotwatcher import LolWatcher, ApiError
from src.settings import Settings
from database.connections.mongo_conn import client
from dagster import AssetIn, asset, get_dagster_logger
import json
import os

settings = Settings()
database = client[settings.mongo_database]
collection = database[settings.mongo_collection]
lol_watcher = LolWatcher(settings.riot_key)
my_region = settings.region


@asset
def fetch_match_ids() -> list:
    logger = get_dagster_logger()
    start_time = "1699658412"
    """
    Fetches all match ids from a starting point.

    Args:
        start_time (str): Start point Datetime in epoch timestamp for data fetch.

    Returns:
        list: A list with match ids.
    """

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
        logger.info("Data Length: %s", data_length)

    return match_ids_list


# @asset(ins={"match_ids_list": AssetIn(fetch_match_ids)})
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


# @asset(ins={"match_list": AssetIn(fetch_match_data)})
@asset
def insert_match_data(fetch_match_data: list) -> None:
    logger = get_dagster_logger()
    """
    Insert all matches JSON data from a list to a MongoDB database collection.

    Args:
        match_list (list): List of JSON.
    """

    for match in fetch_match_data:
        collection.insert_one(match)
    logger.info("Inserting Data from JSON: FINISHED")
