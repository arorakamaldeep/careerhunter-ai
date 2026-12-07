
from app.models.job import Job
from app.scrapers.base_scraper import BaseJobScraper


class SampleJobScraper(BaseJobScraper):

    def fetch_jobs(self) -> list[Job]:

        jobs = [
            Job(
                title="Senior Java Full Stack Engineer",
                company="ABC Technologies",
                location="Bangalore",
                salary_min=6000000,
                salary_max=7500000,
                experience_years=10,
                skills=["Java", "Spring Boot", "Angular", "Kafka"],
                job_url="https://example.com/jobs/123",
                job_type="Full Stack"
            )
        ]

        return jobs
