import numpy as np
import pandas as pd
from src.constants import single_player_dataframe_columns


def generate_single_player_data(match_json_list: list, puuid: str) -> pd.DataFrame:
    """
    Generates features for a single player from a JSON.

    Args:
        match_json_list (list): List of JSON containing data from matches.
        puuid (str): The puuid for the player in question.

    Returns:
        pd.DataFrame: Dataframe with player features.
    """

    all_player_dataframes = []

    for i in range(len(match_json_list)):
        for player in range(len(match_json_list[i]["info"]["participants"])):
            if match_json_list[i]["info"]["participants"][player]["puuid"] == puuid:
                player_data = match_json_list[i]["info"]["participants"][player]

                match_id = match_json_list[i]["metadata"]["matchId"]
                killing_spree = player_data["killingSprees"]
                double_kills = player_data["doubleKills"]
                triple_kills = player_data["tripleKills"]
                quadra_kills = player_data["quadraKills"]
                penta_kills = player_data["pentaKills"]
                kills = player_data["kills"]
                deaths = player_data["deaths"]
                assists = player_data["assists"]
                summoner_level = player_data["summonerLevel"]
                win = player_data["win"]
                victory_indicator = np.where(player_data["win"] == True, 1, 0)

                player_dataframe = pd.DataFrame(
                    data=[
                        [
                            match_id,
                            puuid,
                            killing_spree,
                            double_kills,
                            triple_kills,
                            quadra_kills,
                            penta_kills,
                            kills,
                            deaths,
                            assists,
                            summoner_level,
                            win,
                            victory_indicator,
                        ]
                    ],
                    columns=single_player_dataframe_columns,
                )

                all_player_dataframes.append(player_dataframe)

    final_dataframe = pd.concat(all_player_dataframes, ignore_index=True)

    return final_dataframe


def create_model_dataframe(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Creates dataframe to be used for model training.

    Args:
        dataframe (pd.DataFrame): Aggregated Dataframe

    Returns:
        pd.DataFrame: Model Dataframe
    """

    feature_dataframe = dataframe.copy()

    model_dataframe = pd.DataFrame(
        {
            "matchId": [feature_dataframe["matchId"].iloc[0]],
            "puuid": [feature_dataframe["puuid"].iloc[0]],
            "killingSpreesSum": [feature_dataframe["killingSprees"].sum()],
            "killingSpreesMean": [feature_dataframe["killingSprees"].mean()],
            "doubleKillsSum": [feature_dataframe["doubleKills"].sum()],
            "tripleKillsSum": [feature_dataframe["tripleKills"].sum()],
            "quadraKillsSum": [feature_dataframe["quadraKills"].sum()],
            "pentaKillsSum": [feature_dataframe["pentaKills"].sum()],
            "killsSum": [feature_dataframe["kills"].sum()],
            "deathsSum": [feature_dataframe["deaths"].sum()],
            "assistsSum": [feature_dataframe["assists"].sum()],
            "summonerLevel": [feature_dataframe["summonerLevel"].max()],
            "victorySum": [feature_dataframe["victoryIndicator"].sum()],
        }
    )

    model_dataframe["kda"] = np.where(
        model_dataframe["deathsSum"] == 0,
        99,
        (
            (model_dataframe["killsSum"] + model_dataframe["assistsSum"])
            / model_dataframe["deathsSum"]
        ),
    )

    return model_dataframe
