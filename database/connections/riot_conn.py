from riotwatcher import LolWatcher
from src.settings import Settings

settings = Settings()

lol_watcher = LolWatcher(settings.riot_key)
