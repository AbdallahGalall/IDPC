from sqlalchemy import REAL, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.Core.database import Base


class MessageSource(Base):
    __tablename__ = "message_sources"

    message_id: Mapped[int] = mapped_column(
        ForeignKey("messages.id"),
        primary_key=True,
    )

    chunk_ref: Mapped[str] = mapped_column(
        Text,
        primary_key=True,
    )

    document_id: Mapped[int] = mapped_column(
        ForeignKey("documents.id"),
        nullable=False,
        index=True,
    )

    score: Mapped[float] = mapped_column(
        REAL,
        nullable=False,
    )

    snippet: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )