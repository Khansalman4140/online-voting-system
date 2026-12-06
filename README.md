# Online Voting System

A learning-focused full-stack online voting application. This repository contains the **developer-owned application source code**. Infrastructure and deployment automation will be added later on a separate `devops` branch.

## Technology stack

- Backend: Python 3.12, Flask, Flask-SQLAlchemy
- Database: PostgreSQL
- Cache: Redis (results cache; the API can still calculate results if Redis is unavailable)
- Frontend: React + Vite
- Tests: pytest

## Features

- List election candidates
- Submit one vote per voter ID
- Prevent duplicate votes with a database uniqueness constraint
- View vote totals and percentages
- Basic health endpoint
- Backend API tests using SQLite

> **Important:** This is a demonstration project, not an election-ready system. The voter ID field is not authentication or identity verification. Do not use this application for real elections or sensitive voting. A real system needs strong identity verification, authorization, auditability, threat modelling, privacy controls, independent security review, and legally compliant election procedures.

## Repository layout

```text
online-voting-system/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── extensions.py
│   │   ├── models.py
│   │   └── routes.py
│   ├── tests/
│   │   └── test_api.py
│   ├── requirements.txt
│   ├── run.py
│   └── wsgi.py
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── App.jsx
│       ├── main.jsx
│       └── styles.css
├── .env.example
├── .gitignore
├── PROJECT_DEMONSTRATION.md
└── README.md
```

## Prerequisites

- Python 3.12+
- Node.js 22+ and npm
- Git
- PostgreSQL 14+ for the PostgreSQL integration run
- Redis 7+ for the optional results cache

For a quick first run, the backend defaults to a local SQLite database and works without Redis. We will verify the PostgreSQL and Redis integrations as part of the developer setup before beginning the DevOps phase.

## Backend setup (local)

Open a terminal in the repository root. For the first smoke test, leave `DATABASE_URL` and `REDIS_URL` unset; the app uses SQLite and skips Redis. To run against PostgreSQL, create a database/user and export `DATABASE_URL` as shown below.

```bash
cd backend
python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows PowerShell:
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Create a PostgreSQL database and user, then set the environment variables shown in `.env.example`. The backend reads environment variables from the shell; it does not automatically load `.env`.

Example for a local PostgreSQL installation:

```bash
export DATABASE_URL="postgresql://voting_user:voting_password@localhost:5432/voting_db"
export REDIS_URL="redis://localhost:6379/0"
export SECRET_KEY="local-development-only"
export CORS_ORIGINS="http://localhost:5173"
```

On Windows PowerShell, use `$env:DATABASE_URL="..."` syntax instead of `export`.

Start the backend:

```bash
python run.py
```

The backend listens on `http://localhost:5000`. On first startup it creates the demo tables and inserts three sample candidates if the candidate table is empty.

## Frontend setup (local)

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

The Vite development server proxies `/api` and `/health` requests to the Flask backend at `http://localhost:5000`.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Application and database health |
| GET | `/api/candidates` | List candidates |
| POST | `/api/votes` | Cast one vote per voter ID |
| GET | `/api/results` | Return vote totals and percentages |

### Cast a vote

```bash
curl -X POST http://localhost:5000/api/votes \
  -H "Content-Type: application/json" \
  -d '{"voter_id":"demo-voter-001","candidate_id":1}'
```

A voter ID can vote once in this demo. Reusing the same voter ID returns HTTP `409 Conflict`.

### View results

```bash
curl http://localhost:5000/api/results
```

## Run tests

From the repository root:

```bash
cd backend
pip install -r requirements.txt
pytest -q
```

Tests use SQLite and do not require a running PostgreSQL or Redis server.

## Configuration

| Variable | Required | Description |
|---|---|---|
| `SECRET_KEY` | Recommended | Flask secret key |
| `DATABASE_URL` | Yes | SQLAlchemy database URL |
| `REDIS_URL` | No | Redis URL; cache is skipped if unset/unavailable |
| `CORS_ORIGINS` | No | Comma-separated allowed browser origins |

Never commit `.env` files, database passwords, API keys, or production secrets.

## Developer / DevOps ownership

- `main`: application source code and developer-facing documentation.
- `devops`: planned branch for Dockerfiles, Compose, reverse proxy, CI/CD, image registry, EC2 deployment, monitoring, and rollback.

The DevOps branch will be created from the completed `main` branch. Keep application changes and infrastructure changes reviewable and separate.
