# CareerTrack API Reference (v1)

Base URL: `/api/v1`

## Auth
- POST /auth/register
- POST /auth/login
- POST /auth/logout
- POST /auth/refresh
- GET  /auth/me

## Applications
- GET    /applications
- POST   /applications
- GET    /applications/{id}
- PATCH  /applications/{id}
- DELETE /applications/{id}

## Companies
- GET    /companies
- POST   /companies
- GET    /companies/{id}
- PATCH  /companies/{id}
- DELETE /companies/{id}

## Interviews
- GET    /interviews
- POST   /interviews
- PATCH  /interviews/{id}
- DELETE /interviews/{id}

## Skills
- GET  /skills
- POST /skills
- GET  /skills/gaps
- GET  /skills/trending

## Analytics
- GET /analytics/overview
- GET /analytics/funnel
- GET /analytics/trends
- GET /analytics/salary
- GET /analytics/skills
- GET /analytics/companies
- GET /analytics/categories
