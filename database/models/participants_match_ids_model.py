from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from database.connections.postgres_conn import engine
from src.settings import Settings

settings = Settings()
Base = declarative_base()


class ParticipantId(Base):
    """
    Object referencing the participants_match_id table
    """

    __tablename__ = settings.participants_match_ids_table

    data_version = Column("dataVersion", Integer)
    match_id = Column("matchId", String(255), primary_key=True)
    participants = Column("participants", String(255), primary_key=True)
    
    def __init__(self, data_version, match_id, participants):
        self.data_version = data_version
        self.match_id = match_id
        self.participants = participants
        
    def __repr__(self):
        return f'{self.data_version} {self.match_id} {self.participants}'


Base.metadata.create_all(bind=engine)

Session = sessionmaker(bind=engine)
session = Session()
