# Это структура одной задачи в базе данных.
from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime
from app.database import Base


class Task(Base):
    __tablename__ = 'task'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    # completed = Column(Boolean, default=False)

    status = Column(
        String(20),
        nullable=False,
        default='TODO'
    )

    priority = Column(
        String(20),
        nullable=False,
        default='MEDIUM'
    )

    due_date = Column(DateTime, nullable=True)

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False
    )