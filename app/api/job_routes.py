
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.job import Job
from app.models.job_entity import JobEntity
from app.scrapers.sample_scraper import SampleJobScraper
from app.services.job_service import save_jobs

router = APIRouter(prefix="/jobs", tags=["Jobs"])


@router.post("/", response_model=Job)
def create_job(job: Job, db: Session = Depends(get_db)):

    db_job = JobEntity(**job.model_dump(exclude={"id"}))

    db.add(db_job)
    db.commit()
    db.refresh(db_job)

    return db_job


@router.get("/", response_model=list[Job])
def get_jobs(db: Session = Depends(get_db)):

    statement = select(JobEntity)
    result = db.scalars(statement).all()

    return result


@router.post("/discover")
def discover_jobs(db: Session = Depends(get_db)):

    scraper = SampleJobScraper()

    jobs = scraper.fetch_jobs()

    saved_count = save_jobs(jobs, db)

    return {
        "discovered": len(jobs),
        "saved": saved_count,
        "message": "Job discovery completed successfully"
    }
