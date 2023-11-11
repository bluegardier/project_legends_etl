from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from database.connections.postgres_conn import engine
from src.settings import Settings

settings = Settings()
Base = declarative_base()


class MatchData(Base):
    """
    Object referencing the match_summary table
    """

    __tablename__ = settings.match_summary_table

    game_id = Column("matchId", String(255), primary_key=True)
    game_creation = Column("gameCreation", Integer)
    game_duration = Column("gameDuration", Integer)
    game_end_timestamp = Column("gameEndTimestamp", Integer)
    game_mode = Column("gameMode", String(255))
    game_name = Column("gameName", String(255))
    game_start_timestamp = Column("gameStartTimestamp", Integer)
    game_type = Column("gameType", String(255))
    game_version = Column("gameVersion", String(255))
    map_id = Column("mapId", Integer)
    platform_id = Column("platformId", String(255))
    queue_id = Column("queueId", Integer)
    tournament_code = Column("tournamentCode", String(255))

    def __repr__(self):
        return f'{self.game_id} {self.game_creation}'


Base.metadata.create_all(bind=engine)

Session = sessionmaker(bind=engine)
session = Session()
