# Testing and verification

## V2 execution

On November 18, 2026 at 22:01 America/Chicago, the complete V2 suite executed **97 tests: 81 backend/integration and 16 Chromium browser tests**. **97 passed**, with **0 failures, 0 errors, 0 skips**, in **146.451 seconds**. The authoritative V2 result is [test-results-v2.json](test-results-v2.json). Detailed coverage and diagnostic limits are recorded in [v2-validation.md](v2-validation.md).

V2 captures are in `docs/screenshots-v2/`. The V1 report and images below are retained as version history.

## V1 recorded execution

On November 16, 2026 at 19:42 America/Chicago, the combined suite executed **86 tests: 76 backend/integration and 10 Chromium browser tests**. All **86 passed**, with **0 failures, 0 errors, 0 skips**, in **24.183 seconds**. The result is recorded in `test-results.json`.

`manage.py check`, `check --deploy` with production environment values, migration drift detection, JavaScript syntax checking, and static collection also completed successfully. A separate temporary Waitress server returned HTTP 200 for health, login, CSS, and JavaScript and accepted a browser login; see `runtime-smoke.json`. That smoke run stopped its own server and did not administer medication.

For the exact dependency versions exercised here, install with `pip install -r requirements-dev.txt -c constraints-tested.txt`. The constraints capture this Windows/Python 3.14 environment; browser binaries are installed separately through Playwright.

## Reproduction

Install runtime and test dependencies, then install the Playwright Chromium binary:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe manage.py test tests --testrunner tests.runner.ReportRunner --verbosity 2
```

On Unix use `.venv/bin/python` instead. In the original prepared workspace the Python executable is `../../work/.venv/Scripts/python.exe`. When using an existing browser cache, set `PLAYWRIGHT_BROWSERS_PATH` to that directory. Local browser tests need permission to spawn Chromium and listen on loopback.

The reporter now writes [test-results-v2.json](test-results-v2.json) with actual counts, duration, timestamp, skipped cases, and failure diagnostics. Its results refer to the most recent suite executed with that runner. Run the entire `tests` package for a combined report.

## Coverage

Backend tests cover real HTTP endpoints and shared state, including login/logout, inactive accounts, throttling, CSRF, patient/role access, medication safety conflicts, confirmation, verification expiry, independent verifiers, duplicate administration, PRN reassessment, task history, vital corrections, I/O, specimens, signed notes, reassignment, recipient handoffs, chat membership/read status, notifications, order retry protection, private images/QRs, scoped reset, audit immutability, and session expiry.

Chromium tests use visible controls for login/search/navigation/logout, barcode rejection and administration, refresh persistence, Brain completion, vital entry, I/O, assessments, specimen mismatch/collection/printing, messages, handoff/acknowledgment, role restrictions, note signing, LDAs, and admin reset. Responsive assertions check no page-width overflow at **375, 390, 430, 768, and 1280 pixels**. The suite checks for unlabeled form controls/buttons on the patient list and fails on uncaught JavaScript page errors.

Tests start an isolated migrated database and temporary live server. Fast password hashing is enabled only within tests. They do not use hidden workflow bypass endpoints. Seed setup through the ORM is a fixture arrangement, while the browser task itself uses the UI.

## Screenshots and diagnostics

Successful representative browser captures are under `docs/screenshots/`. Failures save diagnostic screenshots to ignored `test-results/`. Screenshots were visually inspected for desktop and mobile usability. They are not evidence of physical scanner operation or complete accessibility conformance.

Initial development runs exposed a Django/Playwright event-loop lifecycle conflict in the test harness, imprecise accessible names on the sign-in arrow/barcode/select controls, and a Python Playwright `.first` property typo in a test. These were corrected before the final full run. Initial failures are not reported as passes; the final JSON is the authoritative execution result.

## Additional checks

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
node --check static/app.js
.\.venv\Scripts\python.exe manage.py collectstatic --noinput
```

For production settings export a real random `SECRET_KEY`, explicit `ALLOWED_HOSTS`, and `DEBUG=0`, then run `manage.py check --deploy`. Do not use `runserver` as a production server.

## Verification boundaries

This is not a clinical validation, penetration test, formal WCAG audit, or measured CUA benchmark. Physical camera access, live peripheral devices, PostgreSQL concurrency, Firefox/WebKit, Docker deployment, remote hosting, and per-visitor demo isolation are not claimed as tested. Native print-dialog behavior is not automated; printable label content and scannable image generation are checked separately.
