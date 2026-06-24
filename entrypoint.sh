#!/bin/sh

mkdir -p /app/backend/staticfiles
mkdir -p /app/backend/media

chown -R appuser:appuser /app/backend/staticfiles
chown -R appuser:appuser /app/backend/media

python manage.py migrate
python manage.py collectstatic --noinput

exec "$@"