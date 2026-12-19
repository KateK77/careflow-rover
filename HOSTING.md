# Render Free + Neon Free demo

Use branch `hosting/render-neon` with Python 3.13, one Render Free web service, and an external Neon PostgreSQL database. This deployment is separate from local evaluation data and preserved test evidence.

Build: `pip install -r requirements-hosted.txt && python manage.py collectstatic --noinput`

Start: `python scripts/start_hosted.py`

Set `DJANGO_SETTINGS_MODULE=config.settings_hosted`, `DATABASE_URL` (Neon direct TLS URL), `HOSTED_SECRET_KEY`, and the application-specific demo flags in Render. Never commit secret values. Startup applies migrations and initializes original synthetic demo records without resetting existing data. Render hosts application code and static assets; Neon stores database records. Free services can sleep and are subject to provider quotas.

Private uploaded files are stored in the Neon database using the hosting storage backend and served through existing authorized download views. They count toward the database storage quota. This new instance does not import files or records from prior local test environments.

Set DEBUG=0 and DEMO_MODE=1. The public synthetic nursing account is nurse.demo with password CareFlow-Demo!2026.
