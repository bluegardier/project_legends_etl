from sqlalchemy import create_engine
from src.settings import Settings

settings = Settings()
DATABASE_URL = "postgresql://{}:{}@{}:{}/{}".format(
    settings.postgres_user,
    settings.postgres_password,
    settings.postgres_host,
    settings.postgres_port,
    settings.postgres_database
    )

engine = create_engine(DATABASE_URL, echo=True)
