# V3 validation and upgrade notes

## Specification and scope

`description_v3.md` is the complete standalone English specification. The earlier `description_v1.md` and `description_v2.md` are unchanged. The dedicated repository remains KateK77/careflow-rover; careflow-ehr is a separate application.

| Area | Implemented behavior and evidence |
|---|---|
| Notification badge | Bell remains visible; zero badge hidden initially and after refresh/Mark all as read. Positive counts have an accessible label. Browser coverage tests 0 → 1 → 0. |
| Task history | Status, full timestamp, staff name/role, original reason and workflow/title context. Server resolves inactive actors without placing them in current staff pickers. |
| Message notifications | Current and legacy events resolve to the exact source conversation. Titles are disclosed only after membership and patient-access checks; missing/deleted sources and revoked access show Conversation unavailable. Message bodies are not added to notifications. |
| Chat chronology | Full calendar-date separators and sent timestamps in the viewer's local timezone. Mobile and desktop screenshots; polling retains composer drafts. |
| Chat empty states | No conversations yet offers New conversation. No matching conversations offers Clear search. Empty threads invite the first message. |
| Observation history | Measured time stays separate from Record details, which contains identity, actor, documentation time, predecessor/replacement links and reason. Originals remain immutable. Narrow-screen table overflow is confined to its panel. |
| Heart-rate trend | Visible measurement date/time and accessible full timestamp on effective measurements only. Older corrections do not replace newer values. |
| Medication availability | Open/PRN views and pending counts exclude discontinued, cancelled, expired and not-yet-started orders. All records & history retains stored occurrence state and administrations. Brain shows derived availability for unclosed tasks; already cancelled/completed tasks retain those terminal states. Mutation endpoints enforce current availability. |

## Executed validation

- Full isolated suite: **107 tests, 107 passed**, 0 failures, 0 errors, 0 skips; 93.223 seconds on the final local run.
- 85 backend/integration checks and 22 Chromium browser workflows. Earlier medication, specimen, notes, device, blood, handoff, authorization, image and operations checks remain included.
- Django system check, `makemigrations --check --dry-run`, Node syntax checks and static asset collection passed.
- Browser screenshots: `docs/screenshots-v3/`; machine-readable report: `docs/test-results-v3.json`.
- Live local smoke: `docs/runtime-v3-smoke.json`, login as charge.demo, retained HR 86/80, correction details, MAR history, notification conversation identity and narrow-screen width, with no JavaScript errors.

Initial development checks exposed a page-wide mobile table overflow and test-fixture sequencing issues around Playwright's event loop and asynchronous reload completion. The layout was constrained to its panel; test data is prepared before browser startup or on an isolated worker thread, and persistence assertions await the rendered page. The final complete run above replaces those failing development runs; none are counted as passing evidence.

## Data preservation and upgrade

The live SQLite database was backed up using SQLite's backup API before implementation, outside Git. V3 has no schema changes, data migration, reseed or reset. All **32 clinical data tables** compared exactly equal after the live check. All **224 existing audit rows** remained unchanged; three login/chart-access audit entries were appended by verification. Authentication sessions are expected to change during login.

Emily Carter remains assigned to Jordan Nurse01. Previously entered observations, corrections, removed devices, notes, handoffs, messages and medication results remain intact. Old orders may now appear as Expired in history because their original end times have passed; the upgrade does not extend orders or create replacement orders. New simulated orders require an authorized physician workflow.

For an existing installation, back up database and private media, run `python manage.py migrate` and `python manage.py collectstatic --noinput`, then restart the application. Do not run demo reset as an upgrade step. The local acceptance server remains `http://127.0.0.1:18081`.

## Reproduce

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
node --check static/app.js
node --check static/login.js
python manage.py test tests --testrunner tests.runner.ReportRunner --verbosity 2 --noinput
```

Tests use a separate migrated database, not the interactive dataset. CI runs the same full suite on Ubuntu and uploads the V3 report and screenshots. Git tags v1/v2 are retained; v3 identifies the release commit.

## Limits

Physical camera and printer output, non-Chromium engines, PostgreSQL concurrency and hosted production deployment were not executed in this iteration. This remains a synthetic clinical-workflow simulation.
