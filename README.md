# 💼 CareerTrack — Full-Stack Job & Career Analytics Platform

CareerTrack is a full-stack job application management and career analytics
platform designed to help job seekers manage their entire job-search journey
in one place — application tracking, interviews, assessments, documents,
skill-gap analysis, salary analytics, and AI-powered career insights.

## Problem

Job searching becomes hard to manage across many simultaneous applications,
CV versions, cover letters, interview dates, and deadlines. CareerTrack
centralizes all of it and turns an unstructured job search into a
data-driven career management system.

## Core Features

- Authentication (JWT + password hashing)
- Career profile management
- Job application tracking with a Kanban pipeline (Saved → Applied →
  Screening → Assessment → Interview → Offer)
- Application timeline / audit trail
- Company management & analytics
- Interview management, calendar, and preparation checklists
- Assessment tracking
- CV & cover-letter version management
- Skills management and skill-gap analysis
- Job description analyzer
- AI CV matcher, AI interview assistant, AI career recommendations
- Job-search analytics: funnel, trends, salary, category, source, company
- Follow-up reminders & notifications
- Career goals, networking tracker, portfolio project tracker
- Career readiness score

## Tech Stack

| Layer               | Technology                  |
|---------------------|------------------------------|
| Frontend            | React + TypeScript + Vite    |
| Styling             | Tailwind CSS + shadcn/ui     |
| Routing             | React Router                 |
| API State           | TanStack Query               |
| Forms               | React Hook Form + Zod        |
| Charts              | Recharts / Plotly            |
| Backend             | Python + FastAPI             |
| ORM                 | SQLAlchemy                   |
| Validation          | Pydantic                     |
| Database            | PostgreSQL                   |
| Migrations          | Alembic                      |
| Auth                | JWT + bcrypt                 |
| Analytics           | Pandas + NumPy + Scikit-learn|
| BI                  | Power BI + DAX                |
| AI                  | LLM API                      |
| Storage             | S3 / Supabase Storage         |
| Cache / Jobs        | Redis + Celery                |
| Testing             | Pytest + Vitest               |
| Containers          | Docker + Docker Compose       |
| CI/CD               | GitHub Actions                |

## Project Structure

```
CareerTrack/
├── frontend/          React + TypeScript app
├── backend/           FastAPI application
│   └── app/
│       ├── api/v1/    Route handlers (auth, applications, companies, ...)
│       ├── models/    SQLAlchemy models
│       ├── schemas/   Pydantic schemas
│       ├── services/  Business logic
│       ├── repositories/  Data access layer
│       ├── database/  DB session / config
│       ├── middleware/
│       ├── utils/
│       └── config/
├── analytics/notebooks/  Jupyter notebooks for data analysis
├── powerbi/           Power BI dashboard files & DAX notes
├── docs/              API docs, architecture, database schema
├── tests/             Cross-cutting / integration tests
├── docker-compose.yml
├── .env.example
└── .gitignore
```

## Getting Started

```bash
# clone
git clone <your-repo-url>
cd CareerTrack

# copy env file and fill in secrets
cp .env.example .env

# run everything with Docker
docker compose up --build
```

Frontend: http://localhost:5173
Backend API docs (Swagger): http://localhost:8000/docs

## Roadmap

1. **Foundation** — repo, React, FastAPI, PostgreSQL, Docker, auth
2. **Core Application** — applications, companies, statuses, search/filter
3. **Career Management** — interviews, assessments, calendar, documents, skills
4. **Analytics** — dashboard, KPIs, funnel, salary/skill/company analytics
5. **AI** — job analyzer, skill extraction, CV matching, interview prep
6. **BI** — SQL queries, Power BI dashboard, DAX measures
7. **Production** — testing, Docker, CI/CD, security, performance, deploy

## Documentation

See `docs/` for API reference, database schema, and architecture diagrams.

## License

MIT (update as needed).
