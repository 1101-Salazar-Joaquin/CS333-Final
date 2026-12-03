#!/bin/bash

set -e

cd "$(dirname "$0")"

echo "Starting automated deployment..."

docker compose -p finance-tracker-auto -f compose.prod.yaml pull

docker compose -p finance-tracker-auto -f compose.prod.yaml up -d --wait db

docker compose -p finance-tracker-auto -f compose.prod.yaml create --force-recreate app

docker compose -p finance-tracker-auto -f compose.prod.yaml run --rm -T app \
    python -c "from repositories import AccountRepository; AccountRepository().get_all(); print('Database connection verified')"

echo "Automated deployment completed successfully!"
