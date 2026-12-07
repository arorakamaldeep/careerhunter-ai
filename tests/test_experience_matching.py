
from app.models.job import Job
from app.services.job_filter_service import experience_match


test_jobs = [
    Job(title="Senior Java Engineer", company="ABC",
        location="Gurugram", experience_min=8, experience_max=10),

    Job(title="Technical Lead", company="XYZ",
        location="Remote", experience_min=8, experience_max=12),

    Job(title="Technical Architect", company="PQR",
        location="Gurgaon", experience_min=10, experience_max=12),

    Job(title="Engineering Manager", company="LMN",
        location="Remote", experience_min=12, experience_max=15),

    Job(title="AI Engineer", company="DEF",
        location="Gurugram")
]

for job in test_jobs:
    print(
        job.title,
        job.experience_min,
        job.experience_max,
        "->",
        experience_match(job)
    )
