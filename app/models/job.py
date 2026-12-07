
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class Job(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: Optional[int] = None
    title: str
    company: str
    location: str
    salary_min: Optional[float] = None
    salary_max: Optional[float] = None
    experience_years: Optional[int] = None
    skills: list[str] = Field(default_factory=list)
    job_url: Optional[str] = None
    job_type: Optional[str] = None
    experience_min: Optional[int] = None
    experience_max: Optional[int] = None
    experience_status: Optional[str] = None
