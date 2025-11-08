#!/bin/sh
set -e

host="${DB_HOST:-db}"
port="${DB_PORT:-5432}"

echo "Waiting for PostgreSQL at $host:$port ..."

while ! nc -z "$host" "$port"; do
  sleep 1
done

echo "PostgreSQL port is open, waiting a bit more for full startup..."


sleep 7

echo "Database should be ready now."
