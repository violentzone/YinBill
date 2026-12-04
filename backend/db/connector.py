from dotenv import load_dotenv
import os
from sqlalchemy.engine import URL
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

load_dotenv()

url = URL.create(drivername="postgresql+psycopg", username=os.getenv('DB_USERNAME'), password=os.getenv('DB_PASSWORD'), host=os.getenv('DB_HOST'), database=os.getenv('DB_NAME'), port=int(os.environ.get("DB_PORT", 5432)))
aengine = create_async_engine(url)
session_ = async_sessionmaker(aengine, expire_on_commit=False)

async def get_db():
    """ Get db async session """
    async with session_() as session:
        async with session_.begin():
            yield session
