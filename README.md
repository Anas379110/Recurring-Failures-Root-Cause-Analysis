# Recurring Failure Documentation & Root-Cause Analysis

A Django app that logs failures (category, origin, severity, root cause) and detects recurrence: failures that share the same origin and root cause are grouped and counted on the dashboard.

## What is built
- Failure log with categories, origins, severity levels and a resolved flag
- Preventive actions linked to each failure (owner, due date, done)
- Recurrence detection by origin + root cause
- Dashboard with totals, a monthly trend line and a by-category chart (Chart.js)
- JSON endpoint `/api/stats/` and health check `/health/`
- Django admin at `/admin/` for data entry
- Sample records are loaded on first start so the dashboard has data

Live: https://recurring-failures-rca.onrender.com/

## Run
```
cd backend
pip install -r requirements.txt
python manage.py migrate && python manage.py seed_data
python manage.py runserver
```
Or with Docker: `docker compose up --build` (PostgreSQL included).

Set `DATABASE_URL`, `SECRET_KEY` and `DJANGO_SUPERUSER_PASSWORD` as environment variables on a host.

## Stack
Django, PostgreSQL, Chart.js, Docker, Gunicorn, WhiteNoise.
Celery and Redis are not part of this version.
