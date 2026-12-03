
#!/bin/bash

set -e

cd "$(dirname "$0")"

echo "Deploying Personal Finance Tracker..."

docker compose -f compose.prod.yaml pull

docker compose -f compose.prod.yaml up -d --wait db

echo "Deployment successful!"
echo "Launching Personal Finance Tracker..."

docker compose -f compose.prod.yaml run --rm app
