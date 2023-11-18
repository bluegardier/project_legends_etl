import pandas as pd
from database.connections.postgres_conn import engine


def dataframe_query_data(query: str) -> pd.DataFrame:
    """
    Query data from database table and returns a pd.DataFrame.

    Args:
        query (str): SQL Query.

    Returns:
        pd.DataFrame: Resulting query as a DataFrame.
    """

    query_dataframe = pd.read_sql_query(query, engine)

    return query_dataframe


def dataframe_query_table(table: str) -> pd.DataFrame:
    """
    Queries Table from database.

    Args:
        table (str): Table from a database.

    Returns:
        pd.DataFrame: Resulting table as a DataFrame.
    """

    table_dataframe = pd.read_sql_table(table, engine)

    return table_dataframe
