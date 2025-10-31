#!/bin/bash

# Exit on error
set -e

echo "Starting Django application initialization..."

# Wait for database to be available (if needed)
echo "Running database migrations..."
python manage.py migrate --noinput

echo "Creating admin user..."
python manage.py create-admin-user

echo "Filling records with sample data..."
python manage.py fill_records

echo "Initialization complete. Starting Django server..."

# Execute the command passed as arguments
exec "$@"