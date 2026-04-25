from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from config import settings_db

async_engine = create_async_engine(
	url=settings_db.DATABASE_URL_asyncpg,
	echo=False
)
async_session = async_sessionmaker(
	bind=async_engine, 
	expire_on_commit=False
)

async def get_session():
	async with async_session() as session:
		yield session

class Base(DeclarativeBase):
	pass

