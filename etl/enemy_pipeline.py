import pandas as pd
import numpy as np
from database.connections.riot_conn import lol_watcher
from src.settings import Settings
from src.query_utils import dataframe_query_data
from src.processing_data_utils import (
    generate_single_player_data,
    create_model_dataframe
    )
from src.utils import current_time_unix_epoch, filter_same_role_dataframe
from dagster import asset, get_dagster_logger
from database.handlers.enemy_handler import insert_enemy_data
import time

settings = Settings()
my_region = settings.region
player_id = settings.puuid


@asset
def fetch_player_dataframe() -> pd.DataFrame:
    """
    Creates player dataframe

    Returns:
        pd.DataFrame: _description_
    """

    player_query = "SELECT * FROM participants_match_summary"
    player_dataframe = dataframe_query_data(player_query)

    return player_dataframe


@asset
def create_my_team_feature(fetch_player_dataframe: pd.DataFrame) -> pd.DataFrame:
    """


    Args:
        fetch_player_dataframe (pd.DataFrame): _description_

    Returns:
        pd.DataFrame: _description_
    """

    match_team_map = (
        fetch_player_dataframe[fetch_player_dataframe["puuid"] == player_id]
        .set_index("matchId")["teamId"]
        .to_dict()
    )
    fetch_player_dataframe["myTeam"] = (
        fetch_player_dataframe["matchId"].map(match_team_map)
        == fetch_player_dataframe["teamId"]
    )

    return fetch_player_dataframe


@asset
def create_result_dataframe(create_my_team_feature: pd.DataFrame) -> pd.DataFrame:
    """_summary_

    Args:
        create_my_team_feature (pd.DataFrame): _description_

    Returns:
        pd.DataFrame: _description_
    """

    create_my_team_feature["isPlayer"] = np.where(
        create_my_team_feature["puuid"] == player_id, True, False
    )
    filter_dataframe = create_my_team_feature[
        (create_my_team_feature["teamPosition"] == "TOP")
        | (create_my_team_feature["teamPosition"] == "JUNGLE")
    ]
    result_dataframe = filter_dataframe.groupby("matchId", group_keys=False).apply(
        filter_same_role_dataframe
    )
    result_dataframe["playerWin"] = np.where(
        (result_dataframe["win"] == True) & (result_dataframe["isPlayer"] == True), 1, 0
    )

    return result_dataframe


@asset
def insert_enemy_table_data(create_result_dataframe: pd.DataFrame) -> None:
    """_summary_

    Args:
        create_result_dataframe (pd.DataFrame): _description_

    Returns:
        pd.DataFrame: _description_
    """
    final_dataframes = []
    fail_list = []
    success_list = []

    enemy_id = create_result_dataframe[create_result_dataframe["puuid"]!=player_id]["puuid"].to_list()

    for enemy in enemy_id:

        try:

            print(f"Fetching match id for {enemy}")
            match_ids = lol_watcher.match.matchlist_by_puuid(
                    region=my_region,
                    puuid=enemy,
                    end_time=current_time_unix_epoch(),
                    count=20,
                )

            match_json_list = []
            for match in match_ids:
                match_json = lol_watcher.match.by_id(region=my_region, match_id=match)
                match_json_list.append(match_json)

            try:
                single_player_dataframe = generate_single_player_data(match_json_list, enemy)
                model_dataframe = create_model_dataframe(single_player_dataframe)
                insert_enemy_data(model_dataframe)
                final_dataframes.append(model_dataframe)
                success_list.append(match)
                print(f"Sucessful Match {match} processed!")

            except Exception as e:
                print(f"Error trying to insert data into database: {e}")
                continue

        except Exception as e:
            print(f"Connection Error: {e}")
            time.sleep(60)
            fail_list.append(enemy)

            continue
