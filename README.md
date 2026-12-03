
# Personal Finance Tracker

## Project Overview

The Personal Finance Tracker is a Python command-line application that allows users to manage financial accounts, track income and expenses, set monthly budgets, and generate financial reports using PostgreSQL.

This project was enhanced for the CS 333 Final Project by implementing automated testing, CI/CD, Docker containerization, and deployment.

## Technologies Used

- Python 3.14
- PostgreSQL 18
- pytest and pytest-cov
- Ruff
- Git and GitHub
- GitHub Actions
- Docker and Docker Compose
- GitHub Container Registry

## Testing Results

| Metric | Result |
|---|---:|
| Unit Tests | 71/71 Passed |
| Integration Tests | 7/7 Passed |
| Total Tests | 78/78 Passed |
| Unit Test Coverage | 99.15% |
| Required Coverage | 75% |
| Ruff Linting | Passed |

## CI/CD Pipeline

GitHub Actions automatically runs linting, unit tests, coverage verification, and integration tests when changes are pushed to GitHub.

After successful CI on the main branch, the Docker image is automatically built and published to GitHub Container Registry.

## Deployment

Requirements: Docker, Docker Compose, and a configured .env file.

Copy .env.example to .env and configure the database password.

Run the deployment script:

```bash
chmod +x deploy.sh
./deploy.sh
```

The script downloads the published Docker image, starts PostgreSQL, and launches the Finance Tracker.

## Author

Joaquin Salazar  
University of Nevada, Reno  
CS 333 - Final Project
