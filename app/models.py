import secrets
import string
from datetime import datetime

from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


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
