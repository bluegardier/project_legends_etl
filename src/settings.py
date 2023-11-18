import os
from pydantic_settings import BaseSettings
from dotenv import dotenv_values

config = dotenv_values(".env")


class Settings(BaseSettings):
    """
    App Config
    """
    # App Config
    postgres_host: str = os.environ.get("POSTGRES_HOST", "localhost")
    postgres_port: int = os.environ.get("POSTGRES_PORT", 5432)
    postgres_database: str = os.environ.get(
        "POSTGRES_DATABASE",
        "postgres_legends"
        )
    postgres_user: str = os.environ.get("POSTGRES_USER", "postgresadmin")
    postgres_password: str = os.environ.get(
        "POSTGRES_PASSWORD",
        "postgresadmin"
        )
    mongo_host: str = os.environ.get("MONGO_HOST", "localhost")
    mongo_port: int = os.environ.get("MONGO_PORT", 27017)
    mongo_database: str = os.environ.get("MONGO_DATABASE", "legends_database")
    mongo_collection: str = os.environ.get(
        "MONGO_COLLECTION",
        "legends_collection"
        )
    mongo_user: str = os.environ.get("MONGO_USER", "mongoadmin")
    mongo_password: str = os.environ.get("MONGO_PASSWORD", "mongoadmin")

    # Handlers Config
    participants_match_ids_table: str = "participants_match_ids"
    participants_match_summary_table: str = "participants_match_summary"
    match_summary_table: str = "match_summary"
    teams_summary_table: str = "teams_summary"
    bans_table: str = "bans"
    champions_table: str = "champions"
    enemy_table: str = "enemy"

    # Riot Api Config
    riot_key: str = os.environ.get("RIOT_KEY", config["RIOT_KEY"])
    region: str = os.environ.get("RIOT_REGION", "br1")
    puuid: str = os.environ.get("PUUID", config["PUUID"])
    data_dragon_version: str = os.environ.get("DATA_DRAGON_VERSION", "13.22.1")

    # Pipeline Config
    start_time: str = os.environ.get("START_TIME", "1689638401")
