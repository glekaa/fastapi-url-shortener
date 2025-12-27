import secrets
import string
from datetime import datetime
from typing import Annotated

from fastapi import Depends
from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

engine = create_async_engine(
    "postgresql+asyncpg://postgres@localhost:5432/url-shortener"
)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session


DbSession = Annotated[AsyncSession, Depends(get_db)]


class Base(DeclarativeBase):
    pass


def generate_short_code() -> str:
    """Generates a code in 'abc123' format: 3 letters followed by 3 digits."""
    letters = "".join(secrets.choice(string.ascii_lowercase) for _ in range(3))
    digits = "".join(secrets.choice(string.digits) for _ in range(3))
    return letters + digits


class ShortUrl(Base):
    __tablename__ = "short_urls"

    id: Mapped[int] = mapped_column(primary_key=True)
    url: Mapped[str] = mapped_column(String)
    short_code: Mapped[str] = mapped_column(
        String, index=True, default=generate_short_code, unique=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
    access_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
