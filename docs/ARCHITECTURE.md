# CareerTrack Architecture

```
Client
  ↓
API Routes
  ↓
Middleware
  ↓
Authentication
  ↓
Schema Validation
  ↓
Service Layer
  ↓
Repository Layer
  ↓
SQLAlchemy
  ↓
PostgreSQL
```

Analytics pipeline:

```
PostgreSQL → SQL Queries → Analytics Service → Pandas/Python
  → Aggregated Data → FastAPI → React / Power BI
```

AI pipeline:

```
React → FastAPI → AI Service → LLM API → Structured JSON
  → PostgreSQL → Dashboard
```
