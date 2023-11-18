from datetime import datetime
import pandas as pd


def date_unix_converter(datetime_str: str) -> str:
    """
    Converts datetime to Unix Datetime.

    Args:
        datetime_str (str): Datetime in format YYYY-MM-DD HH:MM:SS

    Returns:
        str: Unix Datetime
    """
    formatted_datetime = datetime.strptime(
        datetime_str,
        "%Y-%m-%d %H:%M:%S"
        )
    unix_timestamp = str(int(formatted_datetime.timestamp()))

    return unix_timestamp


def current_time_unix_epoch() -> int:
    """
    Returns actual timestamp as Unix Timestamp.

    Returns:
        int: Unix Timestamp
    """

    current_time = pd.to_datetime("now")
    unix_epoch_time = current_time.timestamp()

    return int(unix_epoch_time)


def filter_same_role_dataframe(group: pd.DataFrame) -> pd.DataFrame:
    """
    To be used as an apply parameter for a pandas groupby operation.
    Creates a dataframe with enemy roles the same as the player.


    Args:
        group (pd.DataFrame): Grouped dataframe.

    Returns:
        pd.DataFrame: Dataframe filtered with same role enemies.
    """

    player_row = group[group["isPlayer"] == True]

    if player_row.empty:
        return pd.DataFrame()

    opposite_row = group[
        (group["isPlayer"] == False)
        & (group["teamPosition"] == player_row["teamPosition"].values[0])
    ]

    return pd.concat([player_row, opposite_row])
