# Deployment preparation

No remote application or database has been provisioned. The project is ready for operator-managed deployment after reviewing the shared-demo and storage limits below. No free hosting promise is made.

## Local production-style smoke run

```powershell
$env:DEBUG='0'
$env:SECRET_KEY=(python -c 'import secrets; print(secrets.token_urlsafe(64))')
$env:ALLOWED_HOSTS='127.0.0.1,localhost'
$env:SECURE_SSL_REDIRECT='0' # loopback HTTP smoke test only
.\.venv\Scripts\python.exe manage.py collectstatic --noinput
.\.venv\Scripts\waitress-serve.exe --listen=127.0.0.1:8000 config.wsgi:application
```

Secure cookies remain enabled with `DEBUG=0`; use HTTPS for authenticated production use. For a local HTTP interactive demonstration, use the documented development command instead. The production-style loopback command above is intended to verify server and health/static responses, not to weaken cookie settings.

## Hosted settings

Set these in the host's secret/environment system:

- `DEBUG=0`
- `SECRET_KEY`: high-entropy private random value, never the public demo password
- `ALLOWED_HOSTS`: exact hostnames, comma-separated
- `CSRF_TRUSTED_ORIGINS`: exact HTTPS origins, comma-separated
- `DATABASE_URL`: persistent PostgreSQL connection URL with provider-required TLS parameters
- `DEMO_MODE=1` only for an explicitly synthetic demonstration
- `TIME_ZONE=America/Chicago` or your chosen display zone

Keep HTTPS redirect, secure cookies, HTTP-only sessions, and HSTS enabled. Terminate TLS at a trusted reverse proxy. Configure Waitress's trusted proxy settings only for the actual proxy; do not blindly trust user-supplied forwarded headers. If the platform terminates TLS and forwards HTTP, configure trusted scheme forwarding at the server/proxy boundary to avoid redirect loops.

## Release commands

```bash
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py seed_demo
python manage.py check --deploy
waitress-serve --listen=0.0.0.0:8000 config.wsgi:application
```

`seed_demo` is idempotent and refuses to seed when demo mode is disabled. Do not automatically reset data on each request or every deployment. Run migrations once per release, not concurrently in all replicas.

## Docker

`Dockerfile` builds the WSGI application. Supply secrets and a PostgreSQL URL at runtime; run migrations as a release job. Mount `/app/private-media` on durable storage accessible to the application. The image does not contain a pre-seeded SQLite database or generated development secret. The supplied Dockerfile is configuration, not a verified cloud deployment.

## Persistence and capacity

- SQLite is suitable for a local demo or carefully managed single-instance host with a persistent disk. It must not be placed on ephemeral container storage if changes should survive restarts.
- Use PostgreSQL for public multi-user use. Provider sleep/cold-start policies, backup retention, connection limits, disk limits, and pricing must be verified against the actual provider when selected.
- Private images require persistent filesystem storage for this implementation. A later object-storage adapter must preserve authenticated delivery and validation; do not expose the directory publicly.
- WhiteNoise serves collected static assets. Clinical pages/APIs and image/QR responses use private/no-store cache controls.
- A sleeping free-tier instance may delay login or background polling. Free tiers can change or disappear. No specific service plan is assumed.
- Configure monitoring for `/health/`, HTTP errors, database contention, disk use, and backup restore tests.

## Shared public demo policy

Dedicated credentials are intentionally public. Therefore every visitor can assume those roles, and the documented demo administrator can reset the shared synthetic dataset. This is acceptable only for an isolated synthetic demonstration. Do not place real records, private organizational data, or real credentials into this instance. For a more durable public portfolio, add per-visitor isolated datasets, restrict public admin reset, or publish a supervised demo period; those changes are outstanding.

## GitHub

The connected identity was `KateK77`. The available connector supported repository inspection but not new repository creation, and GitHub CLI was not installed. The intended repo lookup returned not found. No repository URL is claimed as published. README publishing commands allow the owner to create the new repo without overwriting any existing project.
