from datetime import datetime
from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import String, DateTime, func, ForeignKey, JSON
from sqlalchemy import Enum as SQLAlchemyEnum
from app.Core.database import Base
from enum import Enum 

class JobStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

class Jobs(Base):
    __tablename__="jobs"

    id:Mapped[int]=mapped_column(
        primary_key=True,
        index=True
    )
    user_id:Mapped[int]=mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )
    session_name:Mapped[str]=mapped_column(
        String(50),
        nullable=False
    )
    status:Mapped[JobStatus]=mapped_column(
        SQLAlchemyEnum(
            JobStatus,
            name="job_status",
            values_callable=lambda enum:[item.value for item in enum]
        )
    )
    created_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
   
    error_message: Mapped[str | None] = mapped_column(
    String(1000),
    nullable=True
    )

    error_details: Mapped[dict | None] = mapped_column(
    JSON,
    nullable=True 
     )

    finished_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

