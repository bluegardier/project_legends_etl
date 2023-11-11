import pandas as pd
from src.settings import Settings
from database.connections.postgres_conn import engine

settings = Settings()


def insert_teams_summary_data(dataframe: pd.DataFrame) -> None:
    """
    Inserts data to teams_summary table from
    Dataframes.

    Args:
        dataframe (pd.DataFrame): Dataframe containing the data for insert.
    """

    dataframe.to_sql(
        settings.teams_summary_table,
        con=engine,
        if_exists="append",
        index=False
        )
