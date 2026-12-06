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
