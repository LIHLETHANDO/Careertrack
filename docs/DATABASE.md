# CareerTrack Database Schema (overview)

Core tables:

- users
- profiles
- applications
- companies
- interviews
- assessments
- skills
- user_skills
- application_skills
- documents
- application_documents
- application_status_history
- notifications
- tasks
- job_descriptions
- ai_analysis

Relationships:

```
USER
 ├── APPLICATIONS
 │      ├── INTERVIEWS
 │      ├── ASSESSMENTS
 │      ├── SKILLS
 │      └── DOCUMENTS
 ├── USER_SKILLS
 ├── DOCUMENTS
 └── NOTIFICATIONS

COMPANY
 └── APPLICATIONS
```

Use Alembic for migrations. Apply foreign keys, indexes, unique
constraints, NOT NULL constraints, and created/updated timestamps
consistently across tables.
