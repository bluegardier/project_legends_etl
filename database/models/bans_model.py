from sqlalchemy import Column, Integer, String, Boolean, BigInteger
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from database.connections.postgres_conn import engine
from src.settings import Settings

settings = Settings()
Base = declarative_base()


class BansData(Base):
    """
    Object referencing the bans table
    """

    __tablename__ = settings.bans_table

    match_id = Column("matchId", String, primary_key=True)
    participant_id = Column("participantId", Integer, primary_key=True)
    champion_id = Column("championId", Integer)

    def __repr__(self):
        return f'{self.match_id} {self.participant_id} {self.champion_id}'


Base.metadata.create_all(bind=engine)

Session = sessionmaker(bind=engine)
session = Session()
