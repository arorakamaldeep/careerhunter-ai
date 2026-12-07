
from app.database.database import SessionLocal
from app.scrapers.sample_scraper import SampleJobScraper
from app.services.job_service import save_jobs


scraper = SampleJobScraper()
jobs = scraper.fetch_jobs()

db = SessionLocal()

try:
    saved_count = save_jobs(jobs, db)
    print(f"New jobs saved: {saved_count}")
finally:
    db.close()
