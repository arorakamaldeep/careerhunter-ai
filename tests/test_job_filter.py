
from app.models.job import Job
from app.services.job_filter_service import filter_jobs


def test_job_filtering_pipeline():

    jobs = [
        Job(
            title="Senior Java Full Stack Engineer",
            company="ABC",
            location="Gurugram",
            salary_min=7000000,
            salary_max=9000000,
            experience_min=8,
            experience_max=12
        ),
        Job(
            title="Technical Lead",
            company="XYZ",
            location="Remote - India",
            salary_min=8000000,
            salary_max=12000000,
            experience_min=10,
            experience_max=12
        ),
        Job(
            title="Senior Java Engineer",
            company="PQR",
            location="Bangalore",
            salary_min=8000000,
            salary_max=10000000,
            experience_min=10,
            experience_max=12
        ),
        Job(
            title="Technical Architect",
            company="LMN",
            location="Gurgaon",
            salary_min=5000000,
            salary_max=6000000,
            experience_min=12,
            experience_max=15
        )
    ]

    results = filter_jobs(jobs)

    assert len(results) == 2

    assert results[0].title == "Senior Java Full Stack Engineer"
    assert results[0].experience_status == "MATCH"

    assert results[1].title == "Technical Lead"
    assert results[1].experience_status == "MATCH"


def test_job_with_12_to_15_years_remains_shortlisted():

    job = Job(
        title="Technical Architect",
        company="ABC",
        location="Gurugram",
        salary_min=8000000,
        salary_max=12000000,
        experience_min=12,
        experience_max=15
    )

    results = filter_jobs([job])

    assert len(results) == 1
    assert results[0].experience_status == "REVIEW"


def test_job_with_undisclosed_salary_and_experience():

    job = Job(
        title="AI Engineer",
        company="XYZ",
        location="Remote - India",
        salary_min=None,
        salary_max=None,
        experience_min=None,
        experience_max=None
    )

    results = filter_jobs([job])

    assert len(results) == 1
    assert results[0].experience_status == "REVIEW"
