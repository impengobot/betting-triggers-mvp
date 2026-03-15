#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
docker compose up -d
echo "Web: http://localhost:3000"
echo "API: http://localhost:8000/docs"
