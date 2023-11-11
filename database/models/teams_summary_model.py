from sqlalchemy import Column, Integer, String, Boolean, BigInteger
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from database.connections.postgres_conn import engine
from src.settings import Settings

settings = Settings()
Base = declarative_base()


class TeamsData(Base):
    """
    Object referencing the teams_summary table
    """

    __tablename__ = settings.teams_summary_table

    match_id = Column("matchId", String, primary_key=True)
    game_id = Column("gameId", BigInteger)
    team_id = Column("teamId", Integer, primary_key=True)
    win = Column("win", Boolean)
    baron_first = Column("baronFirst", Boolean)
    baron_kills = Column("baronKills", Integer)
    champion_first = Column("championFirst", Boolean)
    champion_kills = Column("championKills", Integer)
    dragon_first = Column("dragonFirst", Boolean)
    dragon_kills = Column("dragonKills", Integer)
    inhibitor_first = Column("inhibitorFirst", Boolean)
    inhibitor_kills = Column("inhibitorKills", Integer)
    riftHerald_first = Column("riftHeraldFirst", Boolean)
    riftHerald_kills = Column("riftHeraldKills", Integer)
    tower_first = Column("towerFirst", Boolean)
    tower_kills = Column("towerKills", Integer)

    def __repr__(self):
        return f'{self.match_id} {self.team_id}'


Base.metadata.create_all(bind=engine)

Session = sessionmaker(bind=engine)
session = Session()
