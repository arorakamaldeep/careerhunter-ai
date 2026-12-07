
from app.models.job import Job
from app.services.job_scoring_service import calculate_skill_score
from app.services.job_scoring_service import calculate_salary_score
from app.services.job_scoring_service import calculate_experience_score
from app.services.job_scoring_service import calculate_total_score
from app.services.job_scoring_service import get_match_rating


def test_skill_matching_score():

    job = Job(
        title="Senior Java Full Stack Engineer",
        company="ABC Technologies",
        location="Gurugram",
        salary_min=8000000,
        salary_max=10000000,
        experience_min=8,
        experience_max=12,
        skills=[
            "Java",
            "Spring Boot",
            "Kafka",
            "Angular",
            "React"
        ]
    )

    score = calculate_skill_score(job)

    print("Skill Match Score:", score)

    assert score == 32.0


from app.services.job_scoring_service import calculate_role_score


def test_role_matching_score():

    job = Job(
        title="Senior Java Full Stack Engineer",
        company="ABC Technologies",
        location="Gurugram",
        skills=["Java", "Spring Boot"]
    )

    score = calculate_role_score(job)

    print("Role Match Score:", score)

    assert score == 25.0


def test_salary_score_1_5_crore():
    job = Job(
        title="Technical Architect",
        company="ABC",
        location="Gurugram",
        salary_max=1_50_00_000
    )
    assert calculate_salary_score(job) == 20.0


def test_salary_score_1_crore():
    job = Job(
        title="Technical Lead",
        company="ABC",
        location="Remote",
        salary_max=1_00_00_000
    )
    assert calculate_salary_score(job) == 16.0


def test_salary_score_70_lakh():
    job = Job(
        title="Senior Java Engineer",
        company="ABC",
        location="Gurugram",
        salary_max=70_00_000
    )
    assert calculate_salary_score(job) == 12.0


def test_salary_score_undisclosed():
    job = Job(
        title="AI Engineer",
        company="ABC",
        location="Remote",
        salary_max=None
    )
    assert calculate_salary_score(job) == 5.0


def test_experience_score_8_to_10():
    job = Job(
        title="Senior Java Engineer",
        company="ABC",
        location="Gurugram",
        experience_min=8,
        experience_max=10
    )
    assert calculate_experience_score(job) == 15.0


def test_experience_score_8_to_12():
    job = Job(
        title="Technical Lead",
        company="ABC",
        location="Remote",
        experience_min=8,
        experience_max=12
    )
    assert calculate_experience_score(job) == 15.0


def test_experience_score_12_to_15():
    job = Job(
        title="Technical Architect",
        company="ABC",
        location="Gurugram",
        experience_min=12,
        experience_max=15
    )
    assert calculate_experience_score(job) == 8.0


def test_experience_score_undisclosed():
    job = Job(
        title="AI Engineer",
        company="ABC",
        location="Remote",
        experience_min=None,
        experience_max=None
    )
    assert calculate_experience_score(job) == 5.0


def test_total_job_matching_score():

    job = Job(
        title="Senior Java Full Stack Engineer",
        company="ABC Technologies",
        location="Gurugram",
        salary_min=8000000,
        salary_max=9000000,
        experience_min=8,
        experience_max=12,
        skills=[
            "Java",
            "Spring Boot",
            "Kafka",
            "Angular",
            "React"
        ]
    )

    total_score = calculate_total_score(job)

    print("Total Job Match Score:", total_score)

    assert total_score == 84.0


def test_excellent_match_rating():
    assert get_match_rating(95) == "EXCELLENT"


def test_strong_match_rating():
    assert get_match_rating(84) == "STRONG"


def test_moderate_match_rating():
    assert get_match_rating(68) == "MODERATE"


def test_low_match_rating():
    assert get_match_rating(45) == "LOW"
