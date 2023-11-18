from sqlalchemy import Column, Integer, String, Boolean, BigInteger, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from database.connections.postgres_conn import engine
from src.settings import Settings

settings = Settings()
Base = declarative_base()


class EnemyData(Base):
    """
    Object referencing the enemy_table table
    """

    __tablename__ = settings.enemy_table

    match_id = Column("matchId", String, primary_key=True)
    puuid = Column("puuid", String, primary_key=True)
    killing_spree_sum = Column("killingSpreesSum", Integer)
    killing_spree_mean = Column("killingSpreesMean", Float)
    double_kills_sum = Column("doubleKillsSum", Integer)
    triple_kills_sum = Column("tripleKillsSum", Integer)
    quadra_kills_sum = Column("quadraKillsSum", Integer)
    penta_kills_sum = Column("pentaKillsSum", Integer)
    kills_sum = Column("killsSum", Integer)
    deaths_sum = Column("deathsSum", Integer)
    assists_sum = Column("assistsSum", Integer)
    summoner_level = Column("summonerLevel", Integer)
    victory_sum = Column("victorySum", Integer)
    kda = Column("kda", Float)

    def __repr__(self):
        return f'{self.match_id} {self.puuid}'


Base.metadata.create_all(bind=engine)

Session = sessionmaker(bind=engine)
session = Session()
