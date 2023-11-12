from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from database.connections.postgres_conn import engine
from src.settings import Settings

settings = Settings()
Base = declarative_base()


class ChampionsData(Base):
    """
    Object referencing the bans table
    """

    __tablename__ = settings.champions_table

    champion_name = Column("championName", String, primary_key=True)
    champion_id = Column("championId", Integer, primary_key=True)
    version = Column("version", String)

    def __repr__(self):
        return f'{self.champion_name} {self.champion_id} {self.version}'


Base.metadata.create_all(bind=engine)

Session = sessionmaker(bind=engine)
session = Session()
