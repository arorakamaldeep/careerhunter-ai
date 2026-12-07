# CareerHunter AI

An extensible job-discovery and matching platform built with Python and FastAPI.

CareerHunter AI is being developed to help people organize job opportunities, evaluate role relevance, and focus their search on positions that align with their career goals. The project emphasizes modular design, clear APIs, and keeping application decisions under the user's control.

## Project Status

This project is under active development.

The current implementation includes:
- A REST API for creating and retrieving job listings
- PostgreSQL persistence
- A modular job-source interface with a sample data source
- Configurable job filtering
- Job matching and scoring components
- Automated tests for core functionality

External job-board integrations, production deployment, and end-to-end ranking integration are planned future work. The sample source currently demonstrates the discovery workflow; it is not a live job-board integration.

## Technology Stack

- **Language:** Python
- **API framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Data validation:** Pydantic
- **API documentation:** OpenAPI / Swagger UI
- **Testing:** pytest
- **HTML parsing:** Beautiful Soup (for future or source-specific integrations)

## High-Level Architecture

The application is organized into separate areas for:

- **API:** HTTP endpoints for interacting with the application
- **Core configuration:** Application-level settings
- **Database:** Database connection and session management
- **Models:** Data validation and database entities
- **Scrapers:** Interfaces and implementations for job sources
- **Services:** Job persistence, filtering, and matching logic
- **Tests:** Automated checks for application behavior

## Getting Started

### Prerequisites

- Python 3.11 or later
- PostgreSQL
- Git

### 1. Clone the repository

```bash
git clone https://github.com/arorakamaldeep/careerhunter-ai.git
cd careerhunter-ai
```

### 2. Create and activate a virtual environment

On Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the database

Create a PostgreSQL database for the application, then add a `.env` file in the project root containing your local database connection string:

```env
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@localhost:5432/DATABASE_NAME
```

Replace the placeholders with your local PostgreSQL details. Do not commit `.env` files, passwords, API keys, or other secrets to source control.

### 5. Start the application

```bash
python -m uvicorn app.main:app --reload
```

By default, the local application is available at:

- API: http://127.0.0.1:8000
- Interactive API documentation: http://127.0.0.1:8000/docs

## API Overview

The current API includes endpoints for:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Health check |
| POST | `/jobs/` | Create a job listing |
| GET | `/jobs/` | Retrieve saved job listings |
| POST | `/jobs/discover` | Run the current sample discovery workflow |

Use the interactive API documentation at `/docs` to inspect request and response schemas.

## Running Tests

Run the test suite from the project root:

```bash
python -m pytest -v
```

## Roadmap

Planned areas of development include:

- Integration with supported external job sources
- End-to-end discovery, filtering, and ranking workflow
- Improved duplicate detection and data normalization
- Enhanced job-description analysis
- A user interface for reviewing opportunities
- Notifications and configurable search workflows

## Security

- Keep credentials and tokens in environment variables.
- Do not commit `.env` files or other secrets.
- Use appropriate access controls and secure configuration before deploying the application.
- Review the terms and permitted access methods of any external job source before integrating it.

## Contributing

The project is evolving. For proposed changes, open an issue or submit a pull request with a clear description of the change and relevant tests.

## License

No license has been specified yet. Until a license is added, all rights are reserved by the copyright holder; do not assume the code is available for reuse, redistribution, or modification.
