
from app.scrapers.sample_scraper import SampleJobScraper


scraper = SampleJobScraper()

jobs = scraper.fetch_jobs()

for job in jobs:
    print(job.model_dump())
