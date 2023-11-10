import pandas as pd
import json
import pandas as pd
from src.constants import (
    teams_data_dataframe_columns,
    participants_dataframe_columns,
    match_summary_dataframe_columns,
    participants_ids_data_columns,
)


def create_teams_summary():
    pass


def create_participants_match_data():
    pass


def create_match_summary():
    pass


def create_participants_ids_data(document: dict) -> pd.DataFrame:
    """
    Parses data from JSON to create data for
    participants_match_id table

    Args:
        document (dict): JSON from RIOT API request.

    Returns:
        pd.DataFrame: Dataframe to be insert into participants_match_id table
    """
    dataframe_data_list = []
    for i in range(len(document["metadata"]["participants"])):
        dataframe_data_list_02 = [
            document["metadata"]["dataVersion"],
            document["metadata"]["matchId"],
            document["metadata"]["participants"][i],
        ]

        dataframe_data_list.append(dataframe_data_list_02)

    dataframe_participants = pd.DataFrame(
        data=dataframe_data_list, columns=participants_ids_data_columns
    )

    return dataframe_participants
