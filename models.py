from datetime import date, datetime, timezone
from sqlalchemy import Boolean, Date, DateTime, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Task(Base):

    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)

    owner: Mapped[str] = mapped_column(
        String(64), index=True
    )

    title: Mapped[str] = mapped_column(String(150))

    description: Mapped[str] = mapped_column(
        Text, default=""
    )

    priority: Mapped[str] = mapped_column(
        String(10), default="medium"
    )

    completed: Mapped[bool] = mapped_column(
        Boolean, default=False
    )

    due_date: Mapped[date | None] = mapped_column(
        Date, nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
    def to_dict(self):
        created = self.created_at

        if created.tzinfo is None:
            created = created.replace(tzinfo=timezone.utc)

        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "completed": self.completed,
            "due_date": (
                self.due_date.isoformat()
                if self.due_date else None
            ),
            "created_at": created.isoformat()
        }