
from app.core.job_preferences import (
    MINIMUM_SALARY,
    MINIMUM_EXPERIENCE,
    TARGET_ROLES,
    TARGET_LOCATIONS
)
from app.models.job import Job

def experience_match(job: Job) -> str:
    candidate_experience = MINIMUM_EXPERIENCE

    if job.experience_min is None:
        return "REVIEW"

    if job.experience_min > candidate_experience:
        return "REVIEW"

    return "MATCH"

def filter_jobs(jobs: list[Job]) -> list[Job]:
    shortlisted_jobs = []

    for job in jobs:

        # 1. Salary filter
        if (
            job.salary_max is not None
            and job.salary_max < MINIMUM_SALARY
        ):
            continue

        # 2. Location filter
        location = job.location.lower()

        if not any(
            target.lower() in location
            for target in TARGET_LOCATIONS
        ):
            continue

        # 3. Role filter
        if not any(
            role.lower() in job.title.lower()
            for role in TARGET_ROLES
        ):
            continue

        # 4. Experience compatibility
        experience_status = experience_match(job)

        job.experience_status = experience_status

        shortlisted_jobs.append(job)

    return shortlisted_jobs

from app.core.job_preferences import MINIMUM_EXPERIENCE


def experience_match(job: Job) -> str:
    if job.experience_min is None and job.experience_max is None:
        return "REVIEW"

    candidate_experience = MINIMUM_EXPERIENCE

    if (
        job.experience_min is not None
        and candidate_experience < job.experience_min
    ):
        return "REVIEW"

    return "MATCH"