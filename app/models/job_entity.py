
from sqlalchemy import Integer, String, Float, JSON
from sqlalchemy.orm import Mapped, mapped_column

from app.database.database import Base


class JobEntity(Base):

    __tablename__ = "jobs"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    title: Mapped[str] = mapped_column(String(255), nullable=False)

    company: Mapped[str] = mapped_column(String(255), nullable=False)

    location: Mapped[str] = mapped_column(String(255), nullable=False)

    salary_min: Mapped[float | None] = mapped_column(Float, nullable=True)

    salary_max: Mapped[float | None] = mapped_column(Float, nullable=True)

    experience_years: Mapped[int | None] = mapped_column(Integer, nullable=True)

    experience_min: Mapped[int | None] = mapped_column(Integer, nullable=True)

    experience_max: Mapped[int | None] = mapped_column(Integer, nullable=True)

    skills: Mapped[list[str]] = mapped_column(
        JSON,
        default=list,
        nullable=False
    )

    job_url: Mapped[str | None] = mapped_column(String(1000), nullable=True)

    job_type: Mapped[str | None] = mapped_column(String(100), nullable=True)
