# CareerTrack — Full-Stack Job & Career Analytics Platform

**Built by Lihlethando Funde**

CareerTrack is a full-stack job application and career analytics platform I built to solve a problem that I think many students, graduates, and job seekers experience: keeping track of a job search becomes surprisingly difficult once you start applying to multiple positions.

When applications start piling up, it is easy to lose track of where you applied, which CV you submitted, when you need to follow up, which companies contacted you, what salary was advertised, and which skills keep appearing in job descriptions.

I wanted CareerTrack to be more than another application tracker. The goal was to build something that could actually help a person understand their job search through data.

The platform brings applications, interviews, assessments, companies, documents, skills, salary information, analytics, and AI-powered tools into one place.

---

## Why I Built CareerTrack

I wanted to build a project around a problem that feels real rather than creating another generic CRUD application.

Job searching involves a lot of information, but most of that information is not usually analyzed.

For example, a person might apply to 50 jobs and know that they have applied to 50 positions, but they may not know:

* Which job categories are giving them the most interviews
* Which companies respond most often
* Which CV version performs better
* Which skills employers request most frequently
* Which skills they are missing
* Which application sources produce the best results
* How long companies usually take to respond
* What their average target salary looks like
* At which stage most applications are being rejected

CareerTrack was designed to turn that information into something useful.

Instead of simply asking:

> "How many jobs have I applied for?"

the platform can help answer:

> "What is actually working in my job search?"

---

# The Problem

Managing a job search manually can become messy very quickly.

A typical job search might involve:

* LinkedIn
* Company websites
* Job boards
* Emails
* Google Docs
* Spreadsheets
* Multiple CV versions
* Cover letters
* Calendar reminders
* Interview notes
* Assessment deadlines

Keeping all of this information synchronized is difficult.

CareerTrack provides one central place to manage the process while also using the collected data to provide insights.

---

# Project Goals

The main goals of CareerTrack are to:

* Create a centralized job-search management system
* Make application tracking simple
* Provide a visual application pipeline
* Track interviews and assessments
* Organize CV and cover-letter versions
* Track skills and job requirements
* Identify skill gaps
* Analyze application performance
* Track salary information
* Provide career-search analytics
* Introduce useful AI features
* Demonstrate real-world full-stack development
* Demonstrate practical data analytics and business intelligence

---

# Main Features

## 1. Authentication

Users can create and manage their own accounts.

Features include:

* Registration
* Login
* Logout
* JWT authentication
* Secure password hashing
* Protected routes
* User profile management
* Password management

Each user's applications and career information are isolated from other users.

---

# 2. Career Profile

The profile allows users to create a career-focused personal profile.

Information can include:

```text
Name
Professional Title
Location
Education
Experience
Skills
Target Roles
Target Industries
Salary Expectations
Preferred Work Arrangement
```

Example:

```text
Lihlethando Funde

Data Analytics Graduate

Target Roles:
Data Analyst
Business Analyst
Junior Data Scientist

Work Preference:
Remote / Hybrid

Target Salary:
R300,000 – R500,000
```

The profile can later be used by the analytics and AI features to provide more relevant recommendations.

---

# 3. Job Application Tracking

Users can add every job application to CareerTrack.

Each application can contain:

* Company
* Job title
* Job description
* Job URL
* Location
* Employment type
* Salary range
* Application date
* Deadline
* Application source
* Priority
* Notes
* Status

Applications can be searched, filtered, sorted, edited, and deleted.

---

# 4. Application Pipeline

Applications move through different stages.

```text
Saved
   ↓
Applied
   ↓
Screening
   ↓
Assessment
   ↓
Interview
   ↓
Offer
```

Applications can also move into:

```text
Rejected
Withdrawn
No Response
```

This allows users to see their entire job-search pipeline at a glance.

---

# 5. Kanban Board

The application pipeline can be displayed as a Kanban board.

```text
SAVED       APPLIED       SCREENING      INTERVIEW       OFFER
----------------------------------------------------------------
Company A   Company D     Company G      Company J       Company M
Company B   Company E     Company H      Company K
Company C   Company F
```

Applications can be moved between stages as their status changes.

---

# 6. Application Timeline

Every application has its own history.

Example:

```text
03 Aug
Application submitted

05 Aug
Application viewed

08 Aug
Recruiter contacted applicant

10 Aug
Assessment received

12 Aug
Assessment completed

15 Aug
Interview scheduled
```

This gives the user a complete history instead of only showing the current status.

---

# 7. Company Management

Users can keep track of companies they have interacted with.

Company information includes:

* Company name
* Industry
* Location
* Website
* Company size
* Notes

CareerTrack can also calculate company-level performance.

For example:

```text
Applications: 8
Interviews: 3
Offers: 1

Interview Rate: 37.5%
Offer Rate: 12.5%
```

---

# 8. Interview Management

Users can record upcoming and completed interviews.

Information includes:

* Company
* Position
* Interview date
* Interview time
* Interview type
* Interviewer
* Meeting link
* Location
* Notes
* Outcome

Interview types include:

* HR
* Technical
* Coding
* Behavioural
* Panel
* Case Study
* Final Interview

---

# 9. Interview Calendar

The calendar provides an overview of:

* Upcoming interviews
* Assessments
* Application deadlines
* Follow-ups
* Career tasks

This helps prevent important dates from being forgotten.

---

# 10. Interview Preparation

Each interview can have its own preparation checklist.

```text
[ ] Research the company
[ ] Research the position
[ ] Review my CV
[ ] Prepare STAR examples
[ ] Practice technical questions
[ ] Prepare questions for the interviewer
[ ] Check interview link
[ ] Test microphone and camera
```

Interview notes can also be recorded before and after the interview.

---

# 11. Assessment Tracking

Job assessments can have their own records.

Information includes:

* Assessment type
* Date received
* Deadline
* Date completed
* Score
* Result
* Notes

Examples include:

* Coding assessments
* SQL tests
* Data analysis tests
* Case studies
* Aptitude tests
* Personality assessments

---

# 12. CV Management

Job seekers often have different CV versions for different roles.

CareerTrack allows multiple versions to be stored.

Example:

```text
Data Analyst CV
Software Engineer CV
Data Scientist CV
Business Analyst CV
General CV
```

Each application can be linked to the CV that was submitted.

This creates the possibility of answering questions such as:

> Which CV version is getting the most interviews?

---

# 13. Cover Letter Management

Users can also save multiple cover letters.

Examples:

* General cover letter
* Data Analyst cover letter
* Software Engineer cover letter
* Company-specific cover letter

Each cover letter can be connected to an application.

---

# 14. Skills Management

CareerTrack separates skills into:

### My Skills

Skills the user currently has.

```text
Python
SQL
Excel
Power BI
React
Git
PostgreSQL
```

### Required Skills

Skills extracted from jobs.

```text
Python
SQL
AWS
Azure
Docker
Spark
Tableau
Machine Learning
```

This makes it easier to identify patterns across job descriptions.

---

# 15. Skill-Gap Analysis

One of the main analytics features is skill-gap analysis.

CareerTrack compares the skills a user has with the skills employers are requesting.

Example:

```text
Strong Matches

Python       ✓
SQL          ✓
Excel        ✓
Power BI     ✓

Potential Skill Gaps

AWS          -
Docker       -
Spark        -
Azure        -
```

The system can calculate a job-skill match score and show areas where the user could improve.

---

# 16. Job Description Analyzer

A user can paste a job description into CareerTrack.

The system can extract:

* Job title
* Required skills
* Qualifications
* Experience
* Location
* Employment type
* Salary
* Important keywords

Example:

```text
Role:
Junior Data Analyst

Required Skills:
Python
SQL
Excel
Power BI
Tableau

Experience:
1–2 years

Education:
Bachelor's Degree
```

This information can then be connected to the user's skill profile.

---

# 17. AI CV Matcher

Users can upload a CV and compare it against a job description.

The system can produce:

```text
Overall Match: 82%

Skills Match: 88%
Experience Match: 79%
Education Match: 100%
```

It can also highlight missing keywords and areas that could be strengthened.

Example:

```text
Missing or Weak Areas:

Azure
Tableau
ETL
Data Warehousing
```

The purpose is to help users understand how closely their existing CV aligns with a specific role.

---

# 18. AI Interview Assistant

CareerTrack can generate interview preparation based on a job description.

It can produce:

### Technical Questions

Questions related to:

* SQL
* Python
* Data analysis
* Software development
* Role-specific technologies

### Behavioural Questions

Questions around:

* Teamwork
* Conflict
* Leadership
* Problem solving
* Failure
* Working under pressure

It can also provide STAR-style preparation prompts.

---

# 19. AI Career Assistant

The AI assistant can analyze the user's application history and provide observations.

For example:

> You have applied to more Data Analyst roles than Software Engineering roles, and your Data Analyst applications currently have a higher interview rate.

It can then suggest areas to investigate, such as:

* Targeting certain job categories
* Improving specific skills
* Updating a CV
* Increasing applications in stronger categories
* Preparing for common interview topics

The AI is intended to support the user rather than make decisions for them.

---

# 20. Job Search Analytics

This is one of the most important parts of the project.

The platform converts application data into measurable KPIs.

### Main KPIs

```text
Total Applications
Total Interviews
Total Assessments
Total Offers
Total Rejections
Interview Rate
Offer Rate
Average Salary
```

---

# 21. Application Funnel

CareerTrack visualizes the journey from application to offer.

```text
127 Applications
       ↓
42 Screenings
       ↓
18 Interviews
       ↓
11 Assessments
       ↓
3 Offers
```

This makes it easier to identify where applications are dropping off.

---

# 22. Conversion Metrics

### Application-to-Interview Rate

```text
Interviews ÷ Applications × 100
```

### Interview-to-Offer Rate

```text
Offers ÷ Interviews × 100
```

### Overall Offer Rate

```text
Offers ÷ Applications × 100
```

These metrics provide a simple way to evaluate job-search performance.

---

# 23. Application Trends

The dashboard can show:

* Applications by day
* Applications by week
* Applications by month
* Interviews over time
* Offers over time
* Rejections over time

This helps users understand whether their activity is increasing or decreasing.

---

# 24. Salary Analytics

CareerTrack can analyze salary information across applications.

Metrics include:

* Minimum salary
* Maximum salary
* Average salary
* Median salary
* Salary by role
* Salary by company
* Salary by industry
* Salary by location

Example:

```text
Data Analyst
Average: R420,000

Business Analyst
Average: R470,000

Data Scientist
Average: R650,000
```

---

# 25. Job Category Analytics

Users can compare different career paths.

For example:

```text
Data Analyst
Business Analyst
Data Scientist
Data Engineer
Software Engineer
BI Developer
```

For each category, the platform can show:

* Number of applications
* Interview rate
* Offer rate
* Average salary

This can help users understand where their job-search efforts are producing the best results.

---

# 26. Application Source Analytics

Applications can be tracked by source:

```text
LinkedIn
Indeed
Company Website
Recruiter
Referral
University Portal
Career Fair
Other
```

The dashboard can show which sources produce the most applications and interviews.

---

# 27. Career Goals

Users can create monthly or weekly goals.

Example:

```text
August Career Goals

Applications       30 / 40
Interviews           5 / 8
Networking           12 / 15
Courses               2 / 3
```

Progress is displayed visually.

---

# 28. Networking Tracker

CareerTrack can track professional networking activities.

Information includes:

* Contact
* Company
* Position
* Email
* LinkedIn
* Date contacted
* Relationship
* Notes
* Follow-up date

This keeps networking activities connected to the overall job search.

---

# 29. Portfolio Project Tracker

Users can track projects that support their career.

Examples:

* Data analysis projects
* Full-stack applications
* GitHub repositories
* Certifications
* Courses
* Portfolio websites

This can eventually be connected to skill-gap analysis.

---

# 30. Career Readiness

CareerTrack can provide a personal progress dashboard.

Example:

```text
Skills             85%
CV                 90%
Portfolio          78%
Applications       72%
Interview Prep     80%

Overall            81%
```

This is a progress indicator rather than an objective measurement of whether someone is employable.

---

# Frontend

The frontend is designed as a modern SaaS dashboard.

### Technologies

* React
* TypeScript
* Vite
* Tailwind CSS
* shadcn/ui
* React Router
* TanStack Query
* React Hook Form
* Zod
* Recharts
* Plotly
* Axios
* Lucide React

### Design Approach

I wanted the interface to feel professional and useful without making it unnecessarily complicated.

The frontend focuses on:

* Clean layouts
* Simple navigation
* Responsive design
* Reusable components
* Clear information hierarchy
* Interactive charts
* Tables
* Filters
* Search
* Status badges
* Progress indicators
* Loading states
* Empty states
* Error states
* Light and dark modes

---

# Frontend Pages

```text
Landing Page

Authentication
├── Login
├── Register
└── Forgot Password

Dashboard

Applications
├── All Applications
├── Kanban Board
├── Add Application
└── Application Details

Companies
├── Companies
└── Company Details

Interviews
├── Interviews
├── Calendar
└── Interview Details

Assessments

Skills
├── My Skills
├── Required Skills
└── Skill Gap Analysis

Documents
├── CVs
└── Cover Letters

AI Tools
├── Job Analyzer
├── CV Matcher
└── Interview Assistant

Analytics

Career Goals

Networking

Portfolio

Settings
├── Profile
├── Security
└── Preferences
```

---

# Backend

The backend is built using Python and FastAPI.

The backend handles:

* Authentication
* API requests
* Business logic
* Database operations
* Analytics
* AI integrations
* File management
* Notifications
* Validation

### Technologies

* Python
* FastAPI
* SQLAlchemy
* Pydantic
* PostgreSQL
* Alembic
* JWT
* bcrypt
* Pytest

Optional infrastructure:

* Redis
* Celery

---

# Backend Architecture

The backend follows a layered architecture:

```text
Frontend
   ↓
API Routes
   ↓
Middleware
   ↓
Authentication
   ↓
Validation
   ↓
Service Layer
   ↓
Repository Layer
   ↓
SQLAlchemy
   ↓
PostgreSQL
```

Keeping these responsibilities separate makes the project easier to maintain and test.

---

# API

The API uses REST principles and is versioned under:

```text
/api/v1
```

### Authentication

```text
POST /api/v1/auth/register
POST /api/v1/auth/login
POST /api/v1/auth/logout
POST /api/v1/auth/refresh
GET  /api/v1/auth/me
```

### Applications

```text
GET    /api/v1/applications
POST   /api/v1/applications
GET    /api/v1/applications/{id}
PATCH  /api/v1/applications/{id}
DELETE /api/v1/applications/{id}
```

### Companies

```text
GET    /api/v1/companies
POST   /api/v1/companies
GET    /api/v1/companies/{id}
PATCH  /api/v1/companies/{id}
DELETE /api/v1/companies/{id}
```

### Interviews

```text
GET    /api/v1/interviews
POST   /api/v1/interviews
PATCH  /api/v1/interviews/{id}
DELETE /api/v1/interviews/{id}
```

### Skills

```text
GET /api/v1/skills
POST /api/v1/skills
GET /api/v1/skills/gaps
GET /api/v1/skills/trending
```

### Analytics

```text
GET /api/v1/analytics/overview
GET /api/v1/analytics/funnel
GET /api/v1/analytics/trends
GET /api/v1/analytics/salary
GET /api/v1/analytics/skills
GET /api/v1/analytics/companies
GET /api/v1/analytics/categories
```

---

# Database

PostgreSQL is used as the main relational database.

### Main Tables

```text
users
profiles
applications
companies
interviews
assessments
skills
user_skills
application_skills
documents
application_documents
application_status_history
notifications
tasks
job_descriptions
ai_analysis
```

### Relationships

```text
User
 ├── Applications
 │    ├── Interviews
 │    ├── Assessments
 │    ├── Skills
 │    └── Documents
 │
 ├── User Skills
 ├── Documents
 ├── Notifications
 └── Tasks

Company
 └── Applications
```

The database uses:

* Primary keys
* Foreign keys
* Constraints
* Indexes
* Relationships
* Timestamps
* Migrations
* Normalized tables

Alembic is used to manage schema changes.

---

# Analytics Architecture

The analytics layer separates transactional operations from analytical processing.

```text
PostgreSQL
     ↓
SQL Queries
     ↓
Analytics Service
     ↓
Python / Pandas
     ↓
Aggregated Metrics
     ↓
FastAPI
     ↓
React / Power BI
```

This approach allows CareerTrack to function as both a software application and a data analytics project.

---

# Power BI

Power BI is used as an additional business intelligence layer.

### Dashboard 1 — Career Overview

* Applications
* Interviews
* Assessments
* Offers
* Rejections
* Interview rate
* Offer rate

### Dashboard 2 — Application Performance

* Application funnel
* Applications over time
* Status distribution
* Conversion rates

### Dashboard 3 — Skills Intelligence

* Most requested skills
* User skills
* Skill gaps
* Skills by role
* Skills by industry

### Dashboard 4 — Salary Intelligence

* Average salary
* Median salary
* Salary distribution
* Salary by role
* Salary by industry

---

# Python Analytics

Python is used to perform additional analysis.

Libraries include:

```text
Pandas
NumPy
Matplotlib
Plotly
Scikit-learn
```

Potential notebooks:

```text
01_data_cleaning.ipynb
02_application_analysis.ipynb
03_salary_analysis.ipynb
04_skill_analysis.ipynb
05_application_prediction.ipynb
```

---

# Predictive Analytics

An advanced version of CareerTrack can use machine learning to explore patterns in historical application data.

Potential features include:

* Job category
* Skills match
* Experience
* Salary
* Application source
* Company
* CV version
* Application timing

The model could estimate an experimental interview probability.

For example:

```text
Estimated Interview Probability

72%
```

This would be presented as an analytical estimate rather than a guarantee of receiving an interview.

---

# AI Architecture

AI functionality is separated from the main business logic.

```text
React
  ↓
FastAPI
  ↓
AI Service
  ↓
LLM API
  ↓
Structured Response
  ↓
PostgreSQL
  ↓
Dashboard
```

This makes the AI features easier to replace, test, and maintain.

---

# File Storage

CVs, cover letters, and other documents can be stored using:

* AWS S3
* Supabase Storage

The PostgreSQL database stores metadata and file references.

---

# Security

Security considerations include:

* JWT authentication
* Password hashing
* Protected API routes
* Authorization checks
* Input validation
* CORS configuration
* Rate limiting
* Secure file uploads
* File type validation
* Environment variables
* SQL injection protection
* Secure API practices

Sensitive credentials are never stored directly in the source code.

---

# Testing

## Backend

Testing uses:

* Pytest
* FastAPI TestClient

Tests cover:

* Authentication
* Applications
* Companies
* Interviews
* Validation
* Permissions
* Analytics calculations

## Frontend

Testing uses:

* Vitest
* React Testing Library

Tests cover:

* Forms
* Components
* Filters
* Dashboard functionality
* API states
* Error handling

---

# Error Handling

The API uses structured error responses.

Example:

```json
{
  "success": false,
  "error": {
    "code": "APPLICATION_NOT_FOUND",
    "message": "The requested application could not be found."
  }
}
```

The frontend converts technical errors into clear messages that users can understand.

---

# Docker

Docker and Docker Compose are used to make local development easier.

Expected services:

```text
frontend
backend
postgres
redis
```

Architecture:

```text
Browser
   ↓
React
   ↓
FastAPI
   ↓
PostgreSQL
   ↓
Analytics / AI
```

---

# CI/CD

GitHub Actions can automate:

```text
Push Code
    ↓
Run Tests
    ↓
Lint
    ↓
Build
    ↓
Security Checks
    ↓
Deploy
```

This reduces the amount of manual work involved in testing and deploying changes.

---

# Project Structure

```text
CareerTrack/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── hooks/
│   │   ├── services/
│   │   ├── types/
│   │   └── utils/
│   └── package.json
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── repositories/
│   │   ├── database/
│   │   ├── middleware/
│   │   ├── utils/
│   │   └── config/
│   │
│   └── tests/
│
├── analytics/
│   └── notebooks/
│
├── powerbi/
│   ├── dashboards/
│   └── dax/
│
├── docs/
│   ├── architecture/
│   ├── api/
│   └── database/
│
├── tests/
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

---

# Getting Started

## Prerequisites

Install:

* Git
* Docker
* Docker Compose
* Node.js
* Python

PostgreSQL is optional if you are running the database through Docker.

## Clone the Repository

```bash
git clone <your-repo-url>
cd CareerTrack
```

## Configure Environment Variables

```bash
cp .env.example .env
```

Add the required database credentials, authentication secrets, AI API keys, and storage configuration.

## Run with Docker

```bash
docker compose up --build
```

Application URLs:

```text
Frontend:
http://localhost:5173

Backend:
http://localhost:8000

Swagger API Documentation:
http://localhost:8000/docs
```

---

# Challenges I  Face

One of the reasons I chose CareerTrack is because it gives me the opportunity to work through problems that are closer to real software projects.

### Designing the database

There are many relationships between users, applications, companies, skills, documents, interviews, and assessments. Getting the database structure right is important because poor database design would make the rest of the application harder to maintain.

### Managing application history

An application does not simply have one status. It changes over time. I wanted to keep track of that history rather than only storing the latest status.

### Building useful analytics

Creating charts is relatively easy. Creating analytics that actually answer useful questions is harder.

I need to make sure that metrics such as interview rate, offer rate, salary averages, and skill frequency are calculated correctly and actually provide useful information.

### Combining software engineering and analytics

CareerTrack sits between a normal web application and a data project. I need to make sure that the application remains fast and reliable while still allowing more complex analytical queries.

### AI reliability

AI features can produce inconsistent results. One of the challenges is turning unstructured AI responses into structured information that the application can safely use.

### Keeping the application simple

There is a temptation to keep adding features. A major part of the project is deciding which features genuinely improve the product instead of adding complexity for the sake of it.

---

# What I Learned

CareerTrack gives me the opportunity to strengthen skills across several areas rather than focusing on one technology.

### Full-Stack Development

I learned how the frontend, backend, database, APIs, and external services need to work together as one system.

### Backend Development

I gained experience with:

* FastAPI
* REST APIs
* Service layers
* Repository patterns
* Authentication
* Validation
* Error handling

### Database Development

I worked with:

* PostgreSQL
* SQL
* Database relationships
* Foreign keys
* Indexes
* Migrations
* SQLAlchemy

### Data Analytics

I used application data to calculate:

* Conversion rates
* Trends
* Salary statistics
* Skill frequency
* Company performance
* Job-category performance

### Business Intelligence

I learned how to move beyond application dashboards and use Power BI and DAX to create a separate analytical view of the data.

### AI Integration

I learned how AI can be integrated into a real application without making AI the entire application.

### Software Engineering

I also worked on:

* Testing
* Docker
* Git
* CI/CD
* Security
* API documentation
* Modular architecture
* Deployment

---

# Future Improvements

There are several features I would like to explore as CareerTrack develops:

* Job-board integrations
* Browser extension for saving jobs
* Email integration
* Automatic application imports
* Job recommendations
* Advanced CV optimization
* More detailed interview analytics
* Networking analytics
* Career-path recommendations
* Mobile application
* Automated weekly career reports
* Advanced predictive analytics
* More AI-powered career tools
* Calendar integrations
* Automated follow-up email suggestions

---

# Portfolio Value

CareerTrack was intentionally designed to demonstrate more than basic CRUD development.

The project combines:

```text
Frontend Development
        +
Backend Development
        +
Database Design
        +
REST APIs
        +
Authentication
        +
SQL
        +
Python
        +
Data Analytics
        +
Power BI
        +
AI
        +
Testing
        +
Docker
        +
CI/CD
        +
Deployment
```

Through this project, I am able to demonstrate practical experience with both **software engineering and data analytics** while solving a problem that is directly connected to career development and job searching.

---

# Tech Stack

| Area            | Technology              |
| --------------- | ----------------------- |
| Frontend        | React, TypeScript, Vite |
| Styling         | Tailwind CSS, shadcn/ui |
| Routing         | React Router            |
| API State       | TanStack Query          |
| Forms           | React Hook Form, Zod    |
| Charts          | Recharts, Plotly        |
| Backend         | Python, FastAPI         |
| ORM             | SQLAlchemy              |
| Validation      | Pydantic                |
| Database        | PostgreSQL              |
| Migrations      | Alembic                 |
| Authentication  | JWT, bcrypt             |
| Analytics       | Pandas, NumPy           |
| Data Science    | Scikit-learn            |
| Visualization   | Plotly                  |
| BI              | Power BI, DAX           |
| AI              | LLM API                 |
| Storage         | S3 / Supabase Storage   |
| Cache           | Redis                   |
| Background Jobs | Celery                  |
| Testing         | Pytest, Vitest          |
| Containers      | Docker, Docker Compose  |
| CI/CD           | GitHub Actions          |
| Version Control | Git, GitHub             |

---

# Development Roadmap

### Phase 1 — Foundation

* [ ] Repository setup
* [ ] React frontend
* [ ] FastAPI backend
* [ ] PostgreSQL
* [ ] Docker
* [ ] Authentication
* [ ] Database migrations

### Phase 2 — Core Application

* [ ] Applications
* [ ] Companies
* [ ] Application statuses
* [ ] Kanban board
* [ ] Search
* [ ] Filtering
* [ ] Sorting

### Phase 3 — Career Management

* [ ] Interviews
* [ ] Assessments
* [ ] Calendar
* [ ] Documents
* [ ] CV management
* [ ] Cover letters
* [ ] Skills
* [ ] Career goals
* [ ] Networking

### Phase 4 — Analytics

* [ ] Dashboard
* [ ] KPIs
* [ ] Application funnel
* [ ] Application trends
* [ ] Salary analytics
* [ ] Skill analytics
* [ ] Company analytics
* [ ] Job-category analytics

### Phase 5 — AI

* [ ] Job description analyzer
* [ ] Skill extraction
* [ ] CV matching
* [ ] Interview assistant
* [ ] Career recommendations

### Phase 6 — Business Intelligence

* [ ] Analytical SQL queries
* [ ] Power BI data model
* [ ] DAX measures
* [ ] Power BI dashboard

### Phase 7 — Production

* [ ] Automated testing
* [ ] Security review
* [ ] Docker optimization
* [ ] CI/CD
* [ ] Performance optimization
* [ ] Deployment
* [ ] Monitoring

---

# Author

**Lihlethando Funde**

CareerTrack is a personal portfolio project focused on combining my interests in **software development, data analytics, databases, business intelligence, and AI** into one practical application.

The project is also an opportunity for me to demonstrate how I approach a real problem from the initial idea through to database design, development, analytics, testing, and deployment.

---

# License

This project is licensed under the MIT License unless otherwise specified.
