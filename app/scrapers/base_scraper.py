
from abc import ABC, abstractmethod

from app.models.job import Job


class BaseJobScraper(ABC):

    @abstractmethod
    def fetch_jobs(self) -> list[Job]:
        """
        Fetch jobs from an external job source
        and return standardized Job objects.
        """
        pass
