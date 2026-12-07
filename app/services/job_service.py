
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.job import Job
from app.models.job_entity import JobEntity


def save_jobs(jobs: list[Job], db: Session) -> int:
    saved_count = 0

    for job in jobs:

        existing_job = db.scalar(
            select(JobEntity).where(
                JobEntity.job_url == job.job_url
            )
        )

        if existing_job:
            continue

        db_job = JobEntity(**job.model_dump(exclude={"id"}))

        db.add(db_job)
        saved_count += 1

    db.commit()

    return saved_count
