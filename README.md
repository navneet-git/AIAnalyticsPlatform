# AI Analytics Platform

An enterprise-oriented AI Analytics Platform built using Python, FastAPI, PostgreSQL, and Clean Architecture principles.

The platform supports file upload, data processing, analytics, chart recommendations, and data visualization. The project is being incrementally extended toward GenAI, RAG, and Agentic AI capabilities.

---

# Technology Stack

- Python
- FastAPI
- Uvicorn
- PostgreSQL
- SQLAlchemy
- Alembic
- Docker & Docker Compose
- Pandas
- Plotly
- Pydantic

---

# Project Structure

```text
AIAnalyticsPlatform
│
├── docker-compose.yml
│
└── services
    │
    └── file-service
        │
        ├── app
        │   ├── api
        │   ├── application
        │   ├── core
        │   ├── domain
        │   ├── infrastructure
        │   └── main.py
        │
        ├── alembic
        ├── requirements.txt
        ├── .env
        └── README.md