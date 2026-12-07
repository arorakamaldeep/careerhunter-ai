
from app.core.job_preferences import (
    TARGET_SKILLS,
    TARGET_ROLES,
    MATCH_WEIGHTS
)

from app.models.job import Job
from app.core.job_preferences import MINIMUM_EXPERIENCE

def calculate_skill_score(job: Job) -> float:

    # Convert your skills into lowercase values
    candidate_skills = {
        skill.strip().lower()
        for skill in TARGET_SKILLS
    }

    # Convert job-required skills into lowercase values
    required_skills = {
        skill.strip().lower()
        for skill in job.skills
        if skill.strip()
    }

    # Handle jobs without skill information
    if not required_skills:
        return 0.0

    # Find common skills
    matched_skills = candidate_skills.intersection(
        required_skills
    )

    # Calculate matching percentage
    match_percentage = (
        len(matched_skills) / len(required_skills)
    )

    # Convert percentage into weighted score
    score = match_percentage * MATCH_WEIGHTS["skills"]

    return round(score, 2)


def calculate_role_score(job: Job) -> float:

    job_title = job.title.lower()

    matched_role = any(
        role.lower() in job_title
        for role in TARGET_ROLES
    )

    if matched_role:
        return float(MATCH_WEIGHTS["role"])

    return 0.0

def calculate_salary_score(job: Job) -> float:

    salary = job.salary_max

    if salary is None:
        return 5.0

    if salary >= 1_50_00_000:
        return 20.0

    elif salary >= 1_00_00_000:
        return 16.0

    elif salary >= 70_00_000:
        return 12.0

    return 0.0

def calculate_experience_score(job: Job) -> float:

    if job.experience_min is None:
        return 5.0

    if job.experience_min <= MINIMUM_EXPERIENCE:
        return 15.0

    return 8.0


def calculate_total_score(job: Job) -> float:

    skill_score = calculate_skill_score(job)

    role_score = calculate_role_score(job)

    salary_score = calculate_salary_score(job)

    experience_score = calculate_experience_score(job)

    total_score = (
        skill_score
        + role_score
        + salary_score
        + experience_score
    )

    return round(total_score, 2)


from app.core.job_preferences import MATCH_THRESHOLDS


def get_match_rating(score: float) -> str:

    if score >= MATCH_THRESHOLDS["EXCELLENT"]:
        return "EXCELLENT"

    elif score >= MATCH_THRESHOLDS["STRONG"]:
        return "STRONG"

    elif score >= MATCH_THRESHOLDS["MODERATE"]:
        return "MODERATE"

    else:
        return "LOW"
