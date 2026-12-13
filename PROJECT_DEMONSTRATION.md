# Project Demonstration — Online Voting System

> This is the project journey / portfolio case-study document. We will update it phase by phase as the work is completed. Do not mark a phase complete until it has been implemented and verified.

## Project overview

**Project:** Online Voting System — Developer to DevOps  
**Goal:** Demonstrate the full handoff from a completed application to a containerized, automated deployment on AWS EC2.  
**Application stack:** Python Flask, React, PostgreSQL, Redis.  
**Planned DevOps stack:** Git, Docker, Docker Compose, GitHub Actions, Docker Hub, AWS EC2, Nginx, monitoring and rollback.

## Why I started this project

I started this project to understand the real responsibilities of a DevOps Engineer after application development is completed. Instead of only practising individual Docker commands, I want to follow a realistic workflow: receive a developer handover, inspect and run the application, package it, automate image builds, deploy it, and operate it.

## Project phases

| Phase | Scope | Status |
|---|---|---|
| 1 | Developer application, repository structure, API and frontend | In progress |
| 2 | Local application setup and functional verification | Not started |
| 3 | DevOps branch and Dockerfiles | Not started |
| 4 | Docker Compose, networks, volumes and configuration | Not started |
| 5 | GitHub Actions CI and automated tests | Not started |
| 6 | Docker Hub image build, tagging and push | Not started |
| 7 | AWS EC2 preparation and secure access | Not started |
| 8 | Automated deployment to EC2 | Not started |
| 9 | Nginx, domain and HTTPS (if domain is available) | Not started |
| 10 | Health checks, logs, monitoring, backup and rollback | Not started |
| 11 | Final validation, architecture diagram and lessons learned | Not started |

## Developer responsibilities

- Build the Flask backend and React frontend.
- Define API contracts and application configuration.
- Define database models and constraints.
- Provide dependency manifests and run instructions.
- Provide health endpoint and automated tests.
- Document required environment variables and service dependencies.

## DevOps Engineer responsibilities

- Review the developer handover and repository.
- Verify the application before containerization.
- Create and maintain Dockerfiles and Compose configuration.
- Manage image tags and Docker Hub publishing.
- Build CI/CD workflows with safe permissions and secrets.
- Prepare AWS EC2 and deploy approved application versions.
- Configure networking, reverse proxy and TLS.
- Monitor application health and logs.
- Plan backups, rollback and incident troubleshooting.

## Architecture

_To be added after the deployment architecture is implemented and verified._

## Commands and implementation notes

_To be added phase by phase, including the commands actually used and the reason for each._

## Problems encountered and solutions

_To be documented with real errors, root causes and fixes during implementation._

## What I learned

_To be completed after each phase. Include practical skills, not just tool names._

## Final outcome

_To be completed after the application is deployed and verified._

## Evidence

_Add verified GitHub workflow runs, Docker Hub image references, deployment screenshots, health-check output and architecture diagram. Never publish credentials, tokens, private IP details, or sensitive logs._


# Online Voting System --- PROJECT DEMONSTRATION

> **Project type:** Beginner-to-production-style DevOps learning
> project\
> **Application:** Full-stack Online Voting System\
> **Developer branch:** `master`\
> **DevOps branch:** `devops`\
> **Repository:**
> https://github.com/Khansalman4140/online-voting-system\
> **Current milestone:** Manual Docker Compose deployment on AWS EC2 ---
> successful\
> **Documentation status:** Updated through the EC2 browser-access and
> voting test completed on 13 December 2026.

------------------------------------------------------------------------

## 1. Project overview

This project takes a working full-stack voting application and gradually
turns it into a containerized application that can be deployed on an AWS
EC2 virtual machine.

The work is intentionally divided into two responsibilities:

1.  **Developer work:** Build and verify the application itself.
2.  **DevOps work:** Package the application, connect its services,
    configure deployment infrastructure, and automate delivery.

The aim is not simply to make a website open in a browser. The aim is to
understand the complete journey: source code → Git → Docker images →
containers → container networking → persistent storage → AWS EC2 →
public access → CI/CD → troubleshooting.

### 1.1 What the application does

The application provides:

-   A React frontend that displays candidates and election results.
-   A Flask REST API that provides candidate, voting, results, and
    health endpoints.
-   PostgreSQL for persistent application data.
-   Redis as an optional results cache.
-   Nginx to serve the built React frontend and proxy API requests to
    Flask.
-   A demonstration voter ID field and duplicate-vote protection.

The interface explicitly identifies the application as a demonstration.
Voter IDs are not verified identities. This project is not suitable for
conducting a real election.

### 1.2 Current result

As of 13 December 2026, the application has been built into Docker
images and deployed on AWS EC2 with Docker Compose.

Verified during the deployment session:

-   Docker Compose configuration validation succeeded.
-   Backend and Nginx images built successfully.
-   PostgreSQL and Redis containers started and passed their health
    checks.
-   Backend passed its health check.
-   Nginx started and served the frontend.
-   `http://localhost:8080/health` returned HTTP 200 and
    `{"database":"ok","status":"ok"}` from EC2.
-   `http://localhost:8080/api/candidates` returned HTTP 200 and three
    seeded candidates.
-   The EC2 public address was opened in a desktop browser.
-   The voting interface displayed a successful vote message and updated
    election totals. The shared browser screenshot showed 3 votes in
    total: Alex Morgan 1, Jordan Lee 2, Taylor Smith 0.

**Important:** This proves the current manual deployment and the
observed voting flow work. It does not yet mean the entire planned
DevOps roadmap is finished. Docker Hub publishing, GitHub Actions CI/CD,
the full failure-injection troubleshooting phase, and final
documentation review are still future tasks.

------------------------------------------------------------------------

## 2. Project goals and learning outcomes

The project is designed to practise the following:

  -----------------------------------------------------------------------
  Area                                What we are learning
  ----------------------------------- -----------------------------------
  Git and GitHub                      Branching, commits, pushing,
                                      pulling, keeping Developer and
                                      DevOps work separate

  Python / Flask                      Backend application structure, REST
                                      API, configuration through
                                      environment variables

  React / Vite                        Frontend build process and
                                      production static assets

  PostgreSQL                          Relational database, connection
                                      strings, persistent storage

  Redis                               Cache connection, health checks,
                                      cache invalidation

  Docker                              Images, containers, Dockerfiles,
                                      build context, layers

  Docker Compose                      Multi-container application
                                      orchestration and service
                                      dependencies

  Docker networking                   Service-name DNS, isolated
                                      networks, internal-only services

  Docker volumes                      Persistent database data

  Nginx                               Static frontend hosting and reverse
                                      proxy

  AWS EC2                             Linux virtual machine and remote
                                      deployment

  AWS Security Groups                 Inbound network access control

  CI/CD (planned)                     Automated test, image build,
                                      publish, and deployment

  Troubleshooting (planned)           Logs, health checks, network and
                                      application diagnosis
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 3. Architecture

### 3.1 Application request flow

A browser connects to the EC2 public IPv4 address on port `8080`.

The EC2 host maps port `8080` to port `80` inside the Nginx container.
Nginx serves the React production build. When the browser requests
`/api/...` or `/health`, Nginx forwards that request to the Flask
backend container.

The backend connects to PostgreSQL and Redis using Docker Compose
service names.

``` text
User browser
    |
    | HTTP :8080
    v
AWS EC2 public IPv4
    |
    | Docker host port mapping 8080:80
    v
Nginx container (:80)
    |                         \
    | /                       \ /api/* and /health
    v                           v
React static build          Flask/Gunicorn backend (:5000)
                                |                 |
                                |                 |
                                v                 v
                         PostgreSQL            Redis
                         (:5432)               (:6379)
                         persistent            cache
                         named volume
```

### 3.2 Docker Compose network design

Two bridge networks are defined:

-   `edge`: connects Nginx and the backend.
-   `internal`: connects the backend, PostgreSQL, and Redis. It is
    configured with `internal: true`.

Service membership:

  Service        `edge`   `internal` Published host port
  ------------ -------- ------------ ---------------------
  Nginx             Yes           No `8080:80`
  Backend           Yes          Yes None
  PostgreSQL         No          Yes None
  Redis              No          Yes None

This means:

-   The browser reaches Nginx through the EC2 host's port 8080.
-   Nginx can resolve `backend` through Compose's internal service DNS.
-   The backend can resolve `postgres` and `redis`.
-   PostgreSQL and Redis are not directly published to the EC2 host.
-   Only the frontend/reverse-proxy entry point is exposed by Compose.

The `internal: true` network reduces unnecessary connectivity for the
database and cache network. It does not replace AWS firewall controls or
application-level security.

### 3.3 Why Nginx is in front of Flask

The browser does not need to connect directly to Flask on port 5000.

Nginx has two jobs:

1.  Serve the compiled React frontend as static files.
2.  Reverse-proxy API and health requests to the backend.

This creates one browser-facing entry point and keeps the backend,
database, and cache ports unpublished.

------------------------------------------------------------------------

## 4. Repository and branch strategy

Repository:

`https://github.com/Khansalman4140/online-voting-system`

The repository uses `master` as the Developer branch. The DevOps
implementation is performed on a separate `devops` branch.

Current branch arrangement:

``` text
master  -> Developer application code
   \
    devops -> Dockerfiles, Nginx, Compose and deployment configuration
```

The separate branch allows DevOps configuration to be developed without
changing the Developer branch.

### 4.1 Local project location

The project was worked on from this Windows path:

``` text
E:\linux-Devops\online-voting-system-developer-starter\online-voting-system
```

The terminal prompt used was similar to:

``` powershell
PS E:\linux-Devops\online-voting-system-developer-starter\online-voting-system>
```

### 4.2 Branch creation and verification

The DevOps branch was created from the Developer branch and checked out:

``` bash
git switch -c devops
```

If the branch already exists locally, use:

``` bash
git switch devops
```

Verify the active branch:

``` bash
git branch
```

Expected branch listing:

``` text
* devops
  master
```

Do not make the DevOps changes on `master` unless the project workflow
is deliberately changed.

### 4.3 Commit and push

The Docker Compose configuration milestone was committed and pushed. The
recorded commit was:

``` text
847d319 Add Docker Compose deployment configuration
```

Useful Git commands:

``` bash
git status
git branch
git log --oneline --decorate -5
git add .
git commit -m "Describe the change"
git push -u origin devops
```

Before committing, inspect `git status` and make sure `.env` or any real
secret is not staged.

------------------------------------------------------------------------

## 5. Developer-side application

The application has a React/Vite frontend and a Flask backend.

### 5.1 Backend structure

The backend includes these important files:

``` text
backend/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   └── routes.py
├── requirements.txt
├── run.py
├── wsgi.py
└── tests/
    └── test_api.py
```

Responsibilities:

-   `app/__init__.py`: Flask application factory, extension
    initialization, blueprint registration, table creation and demo
    candidate seeding.
-   `app/config.py`: application configuration, mostly read from
    environment variables.
-   `app/extensions.py`: shared SQLAlchemy extension object.
-   `app/models.py`: database models.
-   `app/routes.py`: API endpoints, database operations, and optional
    Redis caching.
-   `run.py`: local Flask development entry point.
-   `wsgi.py`: WSGI entry point used by Gunicorn.
-   `tests/test_api.py`: API tests.

### 5.2 Python dependencies

The backend requirements file contains:

``` text
Flask==3.1.1
Flask-Cors==5.0.0
Flask-SQLAlchemy==3.1.1
psycopg[binary]==3.2.9
redis==6.2.0
gunicorn==23.0.0
pytest==8.4.1
```

Why these packages:

-   Flask: HTTP application and API framework.
-   Flask-Cors: CORS response handling for cross-origin browser
    requests.
-   Flask-SQLAlchemy: database integration and ORM.
-   `psycopg[binary]`: PostgreSQL driver.
-   Redis: Redis client for cache operations.
-   Gunicorn: production-style WSGI server for the Flask app.
-   pytest: automated test framework.

### 5.3 Python environment and local setup notes

The development environment used Python 3.12.3.

The first attempt to create a virtual environment encountered a missing
`ensurepip` / `python3.12-venv` package issue. The environment was
subsequently created and activated successfully.

On Ubuntu, the relevant setup pattern is:

``` bash
sudo apt update
sudo apt install python3.12-venv -y

cd backend
python3 -m venv .venv
source .venv/bin/activate
```

Verify the active interpreter and pip:

``` bash
which python
python --version
which pip
pip --version
```

The successful local virtual environment used:

``` text
/home/salman/online-voting-system/backend/.venv/bin/python
Python 3.12.3
```

Install dependencies:

``` bash
pip install -r requirements.txt
```

The local development entry point was run with:

``` bash
python run.py
```

It started Flask's development server on `127.0.0.1:5000`.

**Development versus deployment:** `run.py` uses Flask's development
server and debug mode. The Docker deployment instead uses Gunicorn. The
development server is useful for local development; Gunicorn is used for
the containerized deployment.

### 5.4 Frontend structure

The frontend is a React application built with Vite.

Important files include:

``` text
frontend/
├── src/
├── index.html
├── package.json
├── package-lock.json
└── vite.config.js
```

The frontend is compiled into static production files using:

``` bash
npm ci
npm run build
```

`npm ci` installs the exact dependency versions described by the lock
file. The output is the `dist/` directory, which is copied into the
Nginx production image.

### 5.5 Backend configuration

The backend configuration reads values from environment variables:

``` python
import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "local-development-only-change-me")
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///voting.db",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    REDIS_URL = os.getenv("REDIS_URL", "")
    CORS_ORIGINS = [
        origin.strip()
        for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
        if origin.strip()
    ]
```

This allows the same application code to run in different environments
with different settings.

For example:

-   Local development can use the SQLite default.
-   Docker Compose supplies a PostgreSQL connection URL.
-   Redis is optional in the application configuration.
-   A deployment can supply a different secret and frontend origin
    without editing Python source code.

Never use the fallback development secret as a real production secret.

### 5.6 Flask app factory and database initialization

The app uses a `create_app()` factory. It loads configuration,
initializes SQLAlchemy, configures CORS, registers the API blueprint,
and initializes database tables and demonstration candidates.

The current educational implementation calls `db.create_all()` and seeds
three demo candidates during application initialization.

This is convenient for a learning project because a new database can be
initialized automatically. For a mature production application, database
schema changes should normally be managed through explicit migrations
(for example, Flask-Migrate/Alembic) rather than relying on
`create_all()` at application startup.

### 5.7 API and Redis behaviour

The backend exposes these known endpoints:

  -----------------------------------------------------------------------
  Endpoint                            Purpose
  ----------------------------------- -----------------------------------
  `GET /health`                       Checks database connectivity and
                                      reports service health

  `GET /api/candidates`               Returns candidate records

  `GET /api/results`                  Returns election result totals

  `POST /api/votes`                   Submits a vote
  -----------------------------------------------------------------------

The backend's Redis helper checks whether `REDIS_URL` is configured,
creates a Redis client, and pings Redis. If Redis is unavailable, the
application can fall back without using the cache.

The results cache uses the key:

``` text
voting:results
```

The recorded cache time-to-live is 15 seconds. When a new vote is
recorded, the results cache is invalidated so a subsequent results
request can retrieve updated data.

The health endpoint checks PostgreSQL with a simple `SELECT 1`. A
healthy database response does not, by itself, prove every other
application dependency is healthy; Redis has its own Compose health
check.

**Do not assume an exact POST JSON payload from this document.** Before
using `curl` to submit a vote, inspect the current route implementation
and frontend request code so that the payload matches the application:

``` bash
sed -n '1,260p' backend/app/routes.py
```

------------------------------------------------------------------------

## 6. DevOps implementation on the `devops` branch

The DevOps work was kept separate from the Developer branch.

At this milestone, the following deployment files have been created and
pushed to the `devops` branch:

``` text
online-voting-system/
├── compose.yaml
├── frontend.Dockerfile
├── docker/
│   └── backend.Dockerfile
├── nginx/
│   └── nginx.conf
├── .env.example
├── .gitignore
├── backend/
└── frontend/
```

### 6.1 Backend Dockerfile

File: `docker/backend.Dockerfile`

``` dockerfile
# Use official Python 3.12 slim image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Prevent Python from writing bytecode
ENV PYTHONDONTWRITEBYTECODE=1

# Display Python logs immediately
ENV PYTHONUNBUFFERED=1

# Install system dependencies if needed
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better layer caching
COPY backend/requirements.txt ./requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend application code
COPY backend/ .

# Expose Flask/Gunicorn application port
EXPOSE 5000

# Run application using Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "wsgi:app"]
```

#### Explanation

-   `FROM python:3.12-slim`: starts from a smaller official Python image
    rather than a full general-purpose OS image.
-   `WORKDIR /app`: sets the working directory inside the image.
-   `PYTHONDONTWRITEBYTECODE=1`: prevents `.pyc` bytecode files from
    being written.
-   `PYTHONUNBUFFERED=1`: makes Python output appear promptly in
    container logs.
-   `apt-get install gcc`: installs a compiler toolchain in case a
    Python dependency needs compilation. Since the PostgreSQL dependency
    uses a binary extra, the compiler may not be necessary for every
    build; it can be removed after confirming the build works without
    it.
-   Copying `requirements.txt` before source code allows Docker to reuse
    the dependency-installation layer when only application code
    changes.
-   `pip install --no-cache-dir`: installs Python packages without
    retaining pip's download cache in the image layer.
-   `COPY backend/ .`: copies backend source into `/app`.
-   `EXPOSE 5000`: documents the port the process listens on. It does
    **not** publish the port to the EC2 host.
-   Gunicorn binds to `0.0.0.0:5000` so other containers on the Docker
    network can connect.

Why Gunicorn instead of `python run.py`? The latter starts Flask's
development server. Gunicorn is a WSGI server intended for serving the
application in a deployment environment.

### 6.2 Frontend multi-stage Dockerfile

File: `frontend.Dockerfile`

``` dockerfile
# ==========================================
# Stage 1: Build React Application
# ==========================================

FROM node:20-alpine AS build

WORKDIR /app

# Copy package files first for dependency caching
COPY frontend/package*.json ./

# Install exact dependencies from package-lock.json
RUN npm ci

# Copy frontend source code
COPY frontend/ .

# Build production-ready React application
RUN npm run build


# ==========================================
# Stage 2: Production Nginx Server
# ==========================================

FROM nginx:alpine AS production

# Remove default Nginx website configuration
RUN rm /etc/nginx/conf.d/default.conf

# Copy custom Nginx configuration
COPY nginx/nginx.conf /etc/nginx/conf.d/default.conf

# Copy React production build from Stage 1
COPY --from=build /app/dist /usr/share/nginx/html

# Nginx listens on port 80
EXPOSE 80

# Keep Nginx running in foreground
CMD ["nginx", "-g", "daemon off;"]
```

#### Why multi-stage build?

The first stage needs Node.js and npm to compile React. The final stage
only needs Nginx and the compiled static files.

This means the final frontend runtime image does not need to contain
Node.js, npm, or the source build toolchain. It is a cleaner runtime
image.

### 6.3 Nginx configuration

File: `nginx/nginx.conf`

``` nginx
server {
    listen 80;
    server_name _;

    # React frontend static files
    root /usr/share/nginx/html;
    index index.html;

    # React routing support
    location / {
        try_files $uri $uri/ /index.html;
    }

    # Forward API requests to Flask backend
    location /api/ {
        proxy_pass http://backend:5000;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Forward health check to backend
    location = /health {
        proxy_pass http://backend:5000/health;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

Explanation:

-   Nginx listens on container port 80.
-   `root` points to the compiled React files.
-   `try_files ... /index.html` supports client-side React routes by
    falling back to the SPA entry page.
-   `/api/` requests are proxied to `backend:5000`.
-   `/health` is proxied to the Flask health endpoint.
-   `backend` is the Compose service name. Docker Compose provides DNS
    resolution between containers on a shared network.
-   The `proxy_pass` URL has no trailing slash, so the original
    `/api/...` URI path is preserved.

### 6.4 Environment template and secrets

File: `.env.example`

The deployment template contains variable names and placeholder values
for:

``` dotenv
# PostgreSQL configuration
POSTGRES_DB=voting_db
POSTGRES_USER=voting_user
POSTGRES_PASSWORD=ChangeThisPassword123

# Flask application secret
SECRET_KEY=replace-with-a-long-random-secret-key

# Frontend origin
CORS_ORIGINS=http://localhost:8080
```

The example file is a template, not a place to store actual credentials.

On EC2, a real `.env` file was created locally on the server with
generated secrets. The actual values must remain private and must never
be copied into this documentation, GitHub, screenshots, or chat.

The secrets were generated using:

``` bash
POSTGRES_PASSWORD=$(openssl rand -hex 24)
SECRET_KEY=$(openssl rand -hex 32)
```

The `.env` file was created on EC2:

``` bash
cat > .env <<EOF
POSTGRES_DB=voting_db
POSTGRES_USER=voting_user
POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
SECRET_KEY=${SECRET_KEY}
CORS_ORIGINS=http://localhost:8080
EOF
```

Then its permissions were restricted:

``` bash
chmod 600 .env
```

`600` means only the file owner can read and write the file. This is a
basic host-level protection, not a full secrets-management system.

**Never run `cat .env` in a shared screenshot or paste its contents into
chat.** If a secret is accidentally exposed, rotate it.

### 6.5 `.gitignore`

The `.gitignore` file excludes virtual environments, Python cache, Node
dependencies, build output, local environment files, and editor/OS
metadata.

``` gitignore
# Python
__pycache__/
*.py[cod]
.venv/
venv/
.pytest_cache/
.coverage
htmlcov/

# Environment and secrets
.env
.env.*
!.env.example

# Node
node_modules/
dist/
npm-debug.log*

# Editors / OS
.vscode/
.idea/
.DS_Store
Thumbs.db
```

The important secret-handling rule is:

-   `.env` is ignored.
-   `.env.example` is allowed to be committed.
-   Real passwords and secret keys must not be committed.

On EC2, this was checked with:

``` bash
git check-ignore .env
```

The output was:

``` text
.env
```

This confirms Git is configured to ignore that file in the checked
working tree.

### 6.6 Docker Compose configuration

File: `compose.yaml`

``` yaml
services:
  # Flask Backend
  backend:
    build:
      context: .
      dockerfile: docker/backend.Dockerfile

    environment:
      SECRET_KEY: ${SECRET_KEY}
      DATABASE_URL: postgresql+psycopg://${POSTGRES_USER}:${POSTGRES_PASSWORD}@postgres:5432/${POSTGRES_DB}
      REDIS_URL: redis://redis:6379/0
      CORS_ORIGINS: ${CORS_ORIGINS:-http://localhost:8080}

    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy

    networks:
      - edge
      - internal

    restart: unless-stopped

    healthcheck:
      test:
        - CMD
        - python
        - -c
        - "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health', timeout=3)"
      interval: 30s
      timeout: 5s
      retries: 3
      start_period: 20s

  # PostgreSQL Database
  postgres:
    image: postgres:16-alpine

    environment:
      POSTGRES_DB: ${POSTGRES_DB}
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}

    volumes:
      - postgres_data:/var/lib/postgresql/data

    networks:
      - internal

    restart: unless-stopped

    healthcheck:
      test:
        - CMD-SHELL
        - pg_isready -U "$$POSTGRES_USER" -d "$$POSTGRES_DB"
      interval: 10s
      timeout: 5s
      retries: 5

  # Redis Cache
  redis:
    image: redis:7-alpine

    networks:
      - internal

    restart: unless-stopped

    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Nginx Frontend
  nginx:
    build:
      context: .
      dockerfile: frontend.Dockerfile

    ports:
      - "8080:80"

    depends_on:
      backend:
        condition: service_healthy

    networks:
      - edge

    restart: unless-stopped

    healthcheck:
      test: ["CMD", "wget", "-q", "-O", "/dev/null", "http://127.0.0.1/"]
      interval: 30s
      timeout: 5s
      retries: 3

# Docker Networks
networks:
  edge:
    driver: bridge

  internal:
    driver: bridge
    internal: true

# Persistent Storage
volumes:
  postgres_data:
```

#### Compose configuration explained

**Build configuration**

The backend and Nginx images are built from the repository root
(`context: .`). The Dockerfile path tells Compose which Dockerfile to
use. A root build context is necessary here because the Dockerfiles copy
files from `backend/`, `frontend/`, and `nginx/`.

**Environment**

Compose interpolates the `.env` values into the service environment. The
backend gets a PostgreSQL URL using the Compose hostname `postgres`, not
`localhost`.

Inside a container, `localhost` refers to that same container. It does
not mean another service or the EC2 host. This is why the backend
database URL uses:

``` text
postgres:5432
```

Redis is addressed by:

``` text
redis:6379
```

**Dependencies and health checks**

`depends_on` with `condition: service_healthy` waits for PostgreSQL and
Redis health checks before starting the backend, and waits for a healthy
backend before starting Nginx.

A health check is an operational test, not merely a process-exists
check:

-   PostgreSQL uses `pg_isready`.
-   Redis uses `redis-cli ping`.
-   Backend makes an HTTP request to `/health`.
-   Nginx requests its local `/` page.

**Restart policy**

`restart: unless-stopped` asks Docker to restart a service after an
unexpected exit, unless it was explicitly stopped.

**Port mapping**

``` yaml
ports:
  - "8080:80"
```

This means:

``` text
EC2 host port 8080 -> Nginx container port 80
```

It does not mean the backend listens on host port 8080. It also does not
publish PostgreSQL or Redis.

**Named volume**

``` yaml
volumes:
  - postgres_data:/var/lib/postgresql/data
```

PostgreSQL writes its data into a Docker-managed named volume. Replacing
or restarting the PostgreSQL container does not normally remove this
volume. Running `docker compose down -v`, however, removes
Compose-managed volumes and can delete the database data. Do not use
`down -v` unless data deletion is intended and backed up.

**Redis has no persistent volume**

Redis is being used as a cache. The database is the persistent source of
truth; cache data can be recreated.

------------------------------------------------------------------------

## 7. AWS EC2 deployment

### 7.1 Deployment environment

The deployment target is an Ubuntu EC2 instance on AWS.

The operator connected to the instance from a WSL Ubuntu terminal using
SSH. The remote shell prompt identified the EC2 user and private
hostname, for example:

``` text
ubuntu@ip-172-31-37-71:~$
```

The private hostname/IP shown in the prompt is an internal EC2 address.
It is not the same thing as the EC2 public IPv4 address used by the
browser.

### 7.2 Docker installation

Docker Engine was installed using Ubuntu packages. Docker was checked
with:

``` bash
docker --version
sudo systemctl status docker
```

The observed Docker version was:

``` text
Docker version 29.1.3
```

The Docker service was active and running.

### 7.3 Docker Compose installation

Initially, this command was unavailable:

``` bash
docker compose version
```

The terminal reported that `docker compose` was an unknown Docker
command. Docker Engine was installed, but the Compose V2 plugin was not
yet installed.

Compose V2 was installed:

``` bash
sudo apt update
sudo apt install docker-compose-v2 -y
```

It was verified:

``` bash
docker compose version
```

Observed version:

``` text
Docker Compose version 2.40.3+ds1-0ubuntu1
```

This is an important troubleshooting lesson: Docker Engine and Docker
Compose are separate components. Installing Docker Engine does not
guarantee the Compose plugin is installed.

### 7.4 Clone the DevOps branch on EC2

The DevOps branch was cloned onto the EC2 instance:

``` bash
git clone -b devops https://github.com/Khansalman4140/online-voting-system.git
cd online-voting-system
```

Verify:

``` bash
git branch
git log -1 --oneline --decorate
```

The observed state included:

``` text
* devops
847d319 (HEAD -> devops, origin/devops) Add Docker Compose deployment configuration
```

This confirmed that EC2 had the expected branch and deployment commit.

### 7.5 Create EC2 environment file

From the repository root on EC2, generate secrets and create `.env`
using the commands in section 6.4.

Then check permissions:

``` bash
ls -l .env
```

Expected permission pattern:

``` text
-rw------- ... .env
```

Check that Git ignores it:

``` bash
git check-ignore .env
```

Expected output:

``` text
.env
```

Do not display the secret values.

### 7.6 Validate Compose before building

Before building or starting containers:

``` bash
sudo docker compose config --quiet
```

This command completed without an error. A confirmation message was then
printed:

``` bash
echo "Compose configuration is valid"
```

Why this matters: it catches YAML and Compose
interpolation/configuration problems before attempting to deploy.

### 7.7 Build the images

Run:

``` bash
sudo docker compose build
```

Observed result:

``` text
[+] Building 2/2
 ✔ backend Built
 ✔ nginx Built
```

Compose built the backend and frontend/Nginx images. PostgreSQL and
Redis use published images and are pulled when starting the stack.

### 7.8 Start the application

Run:

``` bash
sudo docker compose up -d
```

`-d` means detached mode: the containers continue running in the
background after the command returns.

The observed first deployment created:

-   `online-voting-system_edge` network
-   `online-voting-system_internal` network
-   `online-voting-system_postgres_data` volume
-   Redis container
-   PostgreSQL container
-   Backend container
-   Nginx container

The terminal reported PostgreSQL and Redis healthy, backend healthy, and
Nginx started.

### 7.9 Inspect running containers

Useful command:

``` bash
sudo docker compose ps
```

This displays service/container status, health, and published ports.

To view logs:

``` bash
sudo docker compose logs --tail=30 nginx backend postgres redis
```

Observed log evidence:

-   Gunicorn 23.0.0 started and listened on `0.0.0.0:5000`.
-   PostgreSQL completed initialization and reported that it was ready
    to accept connections.
-   Redis reported that it was ready to accept connections.
-   Nginx loaded its configuration and served requests.
-   Nginx health-check requests returned HTTP 200.

The PostgreSQL initialization logs included an initial temporary server
startup/shutdown before the final server startup. This is part of the
official Postgres image's initialization process and was not, by itself,
evidence of a failure.

Redis emitted a memory-overcommit warning. Redis still started and
accepted connections. This warning can be reviewed later; it did not
prevent this demonstration deployment from working.

### 7.10 Test health endpoint from inside EC2

Command:

``` bash
curl -i http://localhost:8080/health
```

Observed response:

``` http
HTTP/1.1 200 OK
Server: nginx/1.31.11
Content-Type: application/json
```

Response body:

``` json
{
  "database": "ok",
  "status": "ok"
}
```

This confirms the request reached Nginx, Nginx proxied the health
request to Flask, and the backend's database check succeeded.

### 7.11 Test candidate API from inside EC2

Command:

``` bash
curl -i http://localhost:8080/api/candidates
```

Observed response was HTTP 200 and returned three demo candidates:

``` json
[
  {
    "bio": "Focused on education and community development.",
    "id": 1,
    "name": "Alex Morgan",
    "party": "Progress Team"
  },
  {
    "bio": "Focused on technology and public services.",
    "id": 2,
    "name": "Jordan Lee",
    "party": "Future Alliance"
  },
  {
    "bio": "Focused on transparency and local initiatives.",
    "id": 3,
    "name": "Taylor Smith",
    "party": "Independent"
  }
]
```

The response also included:

``` text
Access-Control-Allow-Origin: http://localhost:8080
```

The browser is using the same origin for the frontend and API when
accessed through the Nginx entry point. Same-origin requests generally
do not require CORS. The configured CORS value is still present in the
backend configuration.

### 7.12 AWS Security Group and public access

The Compose port mapping publishes EC2 host port 8080. AWS Security
Groups must also allow inbound TCP traffic to that port.

The rule used for testing was:

  Setting                      Value
  ---------------------------- --------------------
  Type                         Custom TCP
  Protocol                     TCP
  Port range                   `8080`
  Source used during testing   `0.0.0.0/0`
  Description                  Online Voting demo

The application was then opened in a desktop browser using the EC2
public IPv4 address:

``` text
http://54.184.204.121:8080
```

The browser screenshot showed the voting page, candidate cards, a
successful vote message, and updated results.

**Security note:** `0.0.0.0/0` means any IPv4 source can attempt to
connect to this port. It was used to make the public demo accessible
during testing. For personal testing, restrict the source to `My IP`
(your current internet public IP, usually represented as a `/32` CIDR).
`My IP` does not require the EC2 instance to be in a private subnet. It
refers to the source address of your browser's internet connection.

If your ISP changes your public IP, update the rule. Do not open
PostgreSQL 5432 or Redis 6379 to the internet. SSH port 22 should also
be restricted to the administrator's source IP where practical.

A public EC2 IPv4 address and a reachable security-group rule mean this
instance is internet reachable. A private subnet is a different VPC
routing design; it is not implied merely because the EC2 operating
system displays a private address such as `172.31.x.x`.

### 7.13 Browser voting test

The desktop browser screenshot captured on 13 December 2026 showed:

-   Application loaded at `54.184.204.121:8080`.
-   Demo voter ID field populated with `O03`.
-   UI message: "Vote recorded successfully."
-   Candidate cards visible.
-   Total displayed as 3 votes cast.
-   Results displayed:
    -   Alex Morgan: 1 vote (33.33%)
    -   Jordan Lee: 2 votes (66.67%)
    -   Taylor Smith: 0 votes (0%)

This is evidence that the user could access the deployed UI and observe
the vote tally update. The screenshot alone does not establish the exact
number of earlier test submissions or prove database persistence after a
container restart. Those need separate repeatable checks.

------------------------------------------------------------------------

## 8. Commands reference

Run these from the project root on EC2 unless otherwise stated.

### 8.1 Status and health

``` bash
sudo docker compose ps
sudo docker compose config --quiet
curl -i http://localhost:8080/health
curl -i http://localhost:8080/api/candidates
```

### 8.2 Logs

``` bash
sudo docker compose logs
sudo docker compose logs --tail=50 backend
sudo docker compose logs --tail=50 nginx
sudo docker compose logs --tail=50 postgres
sudo docker compose logs --tail=50 redis
```

Follow logs live:

``` bash
sudo docker compose logs -f
```

Stop following with `Ctrl+C`. This stops log viewing, not the
containers.

### 8.3 Build and lifecycle

``` bash
sudo docker compose build
sudo docker compose up -d
sudo docker compose restart backend
sudo docker compose restart nginx
sudo docker compose stop
sudo docker compose start
sudo docker compose down
```

Important distinction:

-   `stop`: stops containers but keeps them.
-   `start`: starts previously stopped containers.
-   `restart`: restarts services.
-   `down`: removes containers and Compose-created networks; named
    volumes are retained by default.
-   `down -v`: also removes named volumes. This can destroy database
    data. Avoid it unless intentionally resetting the environment and
    after considering backups.

### 8.4 Container inspection

``` bash
sudo docker ps
sudo docker images
sudo docker network ls
sudo docker volume ls
sudo docker inspect online-voting-system-backend-1
```

Container names can change depending on the Compose project name. Use
`sudo docker compose ps` to see the current names.

### 8.5 Git deployment update

After a change has been committed and pushed to the `devops` branch:

``` bash
git status
git pull origin devops
sudo docker compose build
sudo docker compose up -d
```

Do not pull uncommitted local changes onto EC2. Do not put `.env` into
Git.

------------------------------------------------------------------------

## 9. Troubleshooting record and lessons learned

This section records issues actually encountered. The larger deliberate
troubleshooting lab is still planned.

### 9.1 Python virtual environment creation failed

**Symptom:** Virtual environment creation failed because the system
lacked the required `ensurepip` / `python3.12-venv` support.

**Cause:** The Python venv package was not installed on the Ubuntu
environment.

**Resolution:** Install the matching venv package and create the virtual
environment again:

``` bash
sudo apt update
sudo apt install python3.12-venv -y
python3 -m venv .venv
source .venv/bin/activate
```

**Lesson:** A Python interpreter installation does not always include
the venv support package.

### 9.2 `docker compose` command not found

**Symptom:** Docker reported `docker: unknown command: docker compose`.

**Cause:** Docker Engine was installed, but the Compose V2 plugin was
missing.

**Resolution:**

``` bash
sudo apt update
sudo apt install docker-compose-v2 -y
docker compose version
```

**Lesson:** Verify the Engine and Compose plugin independently.

### 9.3 `docker compose ps` showed no containers

**Symptom:** The first `docker compose ps` showed only the table header.

**Cause:** The images/configuration had been prepared, but the Compose
application had not yet been started.

**Resolution:**

``` bash
sudo docker compose up -d
sudo docker compose ps
```

**Lesson:** `build` creates images; it does not start the application.
`up -d` creates and starts the services.

### 9.4 Redis memory-overcommit warning

**Symptom:** Redis logs warned that memory overcommit should be enabled.

**Observed impact:** Redis still became ready and accepted connections.
The application health and API checks succeeded.

**Optional host-level remediation for later review:**

``` bash
sudo sysctl vm.overcommit_memory=1
echo 'vm.overcommit_memory=1' | sudo tee /etc/sysctl.d/99-redis.conf
```

This changes a Linux kernel setting on the EC2 host. Apply it only when
you understand the host-level impact and have decided it is appropriate.
It was not required to get this demonstration deployment running.

### 9.5 `My IP` versus `0.0.0.0/0`

**Question:** Why can `My IP` work if the EC2 instance was not placed in
a private subnet?

**Explanation:** These are unrelated concepts. `My IP` is the source IP
address of the client connecting to EC2. A private subnet is a VPC
subnet routing arrangement. A public EC2 instance can restrict inbound
access to the user's public IP.

**Observed test:** The application was reachable with a `0.0.0.0/0`
inbound rule. The browser loaded the application and the vote result
changed.

**Next security action:** Restrict port 8080 to `My IP` for personal
testing, and restrict SSH 22 similarly where practical.

### 9.6 Planned troubleshooting lab --- not yet completed

After the normal deployment workflow is complete, deliberately test and
document failures such as:

-   Stop the backend and observe Nginx/API behaviour.
-   Stop Redis and verify the application's cache fallback.
-   Stop PostgreSQL and inspect backend health behaviour.
-   Use an incorrect database password in a controlled test environment
    and inspect connection errors.
-   Temporarily break an Nginx upstream hostname and diagnose proxy
    errors.
-   Remove or change a port mapping and identify why external access
    fails.
-   Test a Security Group rule that does not allow the client source.
-   Restart containers and verify persistent database data.
-   Rebuild after changing application source and confirm the new image
    is running.

For every failure, record: symptom, command/output, root cause, fix,
verification, and what was learned. Do not perform destructive database
tests on data you need to keep.

------------------------------------------------------------------------

## 10. Security and production-readiness notes

This is a learning deployment, not a hardened public election service.

Current considerations and limitations:

1.  **Demonstration identity:** voter IDs are not verified identities.
2.  **No real election security:** the app must not be used for a real
    election.
3.  **HTTP only:** the browser URL uses HTTP, not HTTPS. A real public
    deployment should use a domain and TLS.
4.  **Public IP:** the EC2 instance is reached directly by public IPv4.
    A production architecture may use a load balancer, managed ingress,
    or another controlled entry point.
5.  **Security Group:** restrict inbound access. Do not expose
    PostgreSQL or Redis.
6.  **Secrets:** `.env` is a basic local deployment mechanism. A
    production system should use a managed secret store and rotation
    process.
7.  **Database migrations:** `db.create_all()` is convenient for a demo;
    production schema changes should use migrations.
8.  **Backups:** a named volume provides persistence across container
    replacement, but it is not a backup. Database backup and restore
    must be designed and tested.
9.  **Monitoring:** container health checks are useful, but production
    monitoring, alerting, metrics, and centralized logs are not yet
    implemented.
10. **Availability:** one EC2 instance is a single point of failure.
11. **Image supply chain:** Docker Hub publishing, image versioning,
    scanning, and automated deployment are still planned.
12. **CI/CD credentials:** future GitHub Actions deployment must use
    protected repository secrets or an appropriate identity-based AWS
    authentication method. Never place private keys or tokens in source
    code.

------------------------------------------------------------------------

## 11. Work completed versus remaining

  Work item                                       Status as of 13 Dec 2026
  ----------------------------------------------- --------------------------
  Developer application code in GitHub `master`   Completed
  Separate `devops` branch                        Completed
  Backend Dockerfile                              Completed
  Frontend multi-stage Dockerfile                 Completed
  Nginx reverse-proxy configuration               Completed
  `.env.example` and `.gitignore`                 Completed
  Docker Compose services                         Completed
  Compose networks and PostgreSQL named volume    Completed
  Docker Engine on EC2                            Completed
  Docker Compose V2 on EC2                        Completed
  Clone `devops` branch on EC2                    Completed
  EC2 `.env` created and permissions restricted   Completed
  Compose validation                              Completed
  Backend and frontend image build                Completed
  PostgreSQL and Redis containers healthy         Completed
  Backend health check                            Completed
  Nginx frontend and API routing                  Completed
  EC2 local `curl` health/API tests               Completed
  Public browser access                           Completed
  Browser vote and tally update observed          Completed
  Restart and persistence verification            Not yet verified
  Docker Hub image publishing                     Not started
  GitHub Actions CI workflow                      Not started
  Automated image publishing                      Not started
  Automated EC2 deployment                        Not started
  HTTPS/domain                                    Not started
  Backup and restore exercise                     Not started
  Deliberate troubleshooting lab                  Not started
  Final documentation review                      In progress

------------------------------------------------------------------------

## 12. Next steps

The next actions should be performed one at a time and verified before
moving forward.

### Step 1 --- Verify backend restart and data availability

On EC2, from the project root:

``` bash
sudo docker compose restart backend
```

Then:

``` bash
curl -i http://localhost:8080/api/results
```

Compare the response with the results shown in the browser. This tests
whether the backend can restart and read the existing results from the
database.

This is not yet a complete database persistence test because it restarts
only the backend, not PostgreSQL.

### Step 2 --- Verify PostgreSQL persistence

After confirming the backend is healthy, plan a controlled PostgreSQL
restart:

``` bash
sudo docker compose restart postgres
```

Wait for the database health check and backend recovery:

``` bash
sudo docker compose ps
curl -i http://localhost:8080/health
curl -i http://localhost:8080/api/results
```

The existing named volume should preserve PostgreSQL data across a
container restart. Never use `docker compose down -v` for this test.

### Step 3 --- Publish images to Docker Hub

Tag and push versioned backend and frontend images. Then update Compose
to use published images rather than building everything on the EC2 host.
This stage must include Docker Hub account setup and safe handling of
registry credentials.

### Step 4 --- Add GitHub Actions

Build a CI workflow that runs tests and builds images. Then add a
controlled CD workflow to publish images and deploy to EC2. Use
protected GitHub secrets or a suitable AWS identity mechanism; do not
commit SSH keys or passwords.

### Step 5 --- Complete the troubleshooting lab

Create realistic failures, inspect logs and health checks, fix each
issue, and record the full diagnostic process.

### Step 6 --- Review and finalize this document

Update this document with actual outputs and exact fixes as each
remaining phase is completed. Do not mark a task complete until it has
been run and verified.

------------------------------------------------------------------------

## 13. Final learning summary

The first major deployment milestone demonstrates the following
end-to-end path:

1.  Keep the application code on the Developer branch.
2.  Create a separate DevOps branch.
3.  Write Dockerfiles for the Flask backend and React/Nginx frontend.
4.  Use a multi-stage build for the frontend.
5.  Configure Nginx to serve the frontend and proxy API requests.
6.  Define PostgreSQL, Redis, backend, and Nginx in Docker Compose.
7.  Separate public-facing and internal container communication with two
    Docker networks.
8.  Store PostgreSQL data in a named Docker volume.
9.  Keep real environment values out of Git.
10. Install Docker Engine and Compose on EC2.
11. Clone the correct Git branch onto EC2.
12. Validate Compose, build images, and start the stack.
13. Verify container health, logs, HTTP health, and candidate API
    responses.
14. Open the application through the EC2 public address and test the
    voting interface.

The project is now at a successful manual-deployment milestone. The next
stage is to make delivery repeatable and automated, then test the
system's behaviour under failure.

------------------------------------------------------------------------

## Appendix A --- Important reminders

-   Run EC2 deployment commands in the SSH session connected to the EC2
    Ubuntu machine, not in the Windows PowerShell prompt.
-   Run local Git editing commands in the local project directory unless
    a step explicitly says EC2.
-   Use the `devops` branch for DevOps changes.
-   Never commit `.env`.
-   Never publish PostgreSQL or Redis ports to the public internet.
-   `EXPOSE` in a Dockerfile is documentation; Compose `ports` publishes
    a host port.
-   Inside Compose, use service names such as `backend`, `postgres`, and
    `redis`, not `localhost`, to connect between containers.
-   `docker compose build` builds images; `docker compose up -d` starts
    services.
-   A named volume is persistence, not a backup.
-   Avoid `docker compose down -v` unless you intentionally want to
    remove the named volumes and their data.
-   Record actual command output and observed behaviour. Never document
    an untested step as completed.

## Appendix B --- Evidence checklist

Add screenshots or sanitized command output as the project progresses:

-   [x] Git branch showing `devops`.
-   [x] EC2 clone at commit `847d319`.
-   [x] Compose configuration validation.
-   [x] Backend and Nginx image build success.
-   [x] Compose startup with PostgreSQL, Redis, and backend healthy.
-   [x] EC2 `/health` HTTP 200.
-   [x] EC2 `/api/candidates` HTTP 200.
-   [x] Browser showing deployed voting application and updated results.
-   [ ] Backend restart and result verification.
-   [ ] PostgreSQL restart and persistence verification.
-   [ ] Docker Hub images and tags.
-   [ ] GitHub Actions successful run.
-   [ ] Automated deployment evidence.
-   [ ] Troubleshooting exercises and fixes.
-   [ ] Backup/restore evidence.
