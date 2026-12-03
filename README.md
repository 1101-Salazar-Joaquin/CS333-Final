# Personal Finance Tracker

## Project Overview
A Python-based personal finance application that allows users to manage accounts, track transactions, create budgets, and generate financial reports using PostgreSQL.

## Technologies Used
- Python
- PostgreSQL
- Pytest
- Pytest-Cov
- Ruff
- Git and GitHub
- GitHub Actions
- Docker and Docker Compose
- GitHub Container Registry

## Software Testing
- 71 unit tests
- 99.15% unit test coverage
- 7 integration tests
- 78 total passing tests
- Automated code quality checks using Ruff

## Continuous Integration
GitHub Actions automatically runs linting, unit tests,
coverage checks, and integration tests when code is pushed
or a pull request is opened.

The minimum required unit test coverage is 75%.

## Continuous Deployment
After successful testing on the main branch, GitHub Actions:

1. Builds the Docker image.
2. Publishes the image to GitHub Container Registry.
3. Connects to a self-hosted macOS runner.
4. Pulls the newly published application image.
5. Starts the PostgreSQL database container.
6. Creates the application container.
7. Verifies database connectivity.

Database credentials are managed securely using GitHub Secrets.

## Manual Deployment
Docker Desktop must be installed and running.
Configure a local .env file using .env.example.

Run the following command:

```bash
./deploy.sh
```

## Automated Deployment Requirements
- Active self-hosted GitHub Actions runner
- Running Docker Desktop
- Internet connection
- Configured DB_PASSWORD repository secret

## Testing Results

### Unit Tests and Code Coverage

- 71 unit tests passed.
- 99.15% code coverage.
- Exceeds the required 75% coverage.

![Unit Tests](screenshots/01_Unit_Tests_Coverage.png)

### Integration Tests

- All 7 integration tests passed.
- Exceeds the minimum requirement of 5 integration tests.

![Integration Tests](screenshots/02_Integration_Tests.png)