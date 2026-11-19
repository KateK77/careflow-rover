# V2 validation and upgrade notes

## Scope and preserved state

Description V2 is the complete product specification at `description_v2.md`; `description_v1.md` is an unchanged copy of the original specification. The original implementation remains in Git at `3c0188af53423771cc0a8391dcda7beb1753efff`. This repository is independent of `careflow-ehr`.

The interactive SQLite database was backed up outside Git before changes. V2 does not reseed the demo, alter historical observation values, reactivate removed devices, or erase existing chart records. Migration `0004_device_history` adds device events and explicitly labeled legacy snapshots without inventing historical actors. Original clinical rows and audit history remain unchanged.

## Regression coverage

| Area | Acceptance evidence |
|---|---|
| Corrections | Browser records 84, corrects to 86, checks retained original/reason, reloads Flowsheets and Summary. Backend checks immutable chains, stale rejection, retained measurement timestamps, deterministic ordering, and older corrections not replacing newer measurements. |
| Device lifecycle | Assessment preserves Active status and null removal time. Cancel changes nothing. Removal requires a strict boolean confirmation at the API and an unchecked explicit checkbox in the form. Events preserve both maintenance and removal documentation. |
| Brain | Partial, case-insensitive patient search composes with category/status filters; Task history identifies task and patient; In Progress reasons are retained. |
| Chat | A narrow-screen conversation replaces the list, Back to conversations returns to it, the composer sits above navigation, and polling retains unsent input. Conversation URLs survive refresh. |
| Notifications | A new message opens its actual thread across accounts; read status survives refresh. Legacy message notifications resolve by their recorded message ID. Missing threads do not fall back to another patient. |
| Authentication UI | Role cards remain; the additional clinician selector can sign in Jordan Nurse01. Public choices include only active dedicated demo identities. Full signed-in identity remains visible at 375/390/430/768/1280 pixels and Mobile Preview. |
| Existing workflows | Original medication, barcode, specimen, documentation, handoff, roles, reset, images, blood, operations, and assignment checks remain in the regression suite. |

## Findings and limits of diagnosis

The interactive database had no persisted correction row corresponding to the reported 84-to-86 attempt. Historical audits do not contain enough detail to determine exactly why that individual attempt did not save. Browser regression exposed a separate reproducible stale-interface window: forms closed before chart refresh completed, allowing immediate interaction with old rows. New conversations similarly closed before thread navigation finished. V2 waits for the new view before dismissing these forms and gives corrections an explicit saved-value confirmation.

The legacy LDA endpoint accepted truthy `remove` values and combined assessment/removal in one dialog. Existing audit records do not establish whether a particular past removal was intended. V2 eliminates that ambiguity and rejects removal through the legacy assessment endpoint. Existing Removed records are preserved, not retrospectively reinterpreted.

Browser verification initially found a missing accessible name on the demo-person selector, a closed secondary-tab menu on desktop, missing server routes for conversation deep links, and the stale-interface timing issues. These were corrected and retested. Earlier failing runs are not reported as passes.

## Reproducible validation

From the repository with development dependencies and Playwright Chromium installed:

```powershell
python manage.py test tests --testrunner tests.runner.ReportRunner --verbosity 2 --noinput
python manage.py check
python manage.py makemigrations --check --dry-run
node --check static/app.js
```

Tests use an isolated migrated database. The complete V2 test report is `docs/test-results-v2.json`; the V1 report remains `docs/test-results.json`. Browser screenshots for V2 are under `docs/screenshots-v2/`; V1 screenshots are retained under `docs/screenshots/`.

## Upgrade

Stop the old Rover server, back up its database and private media, run `python manage.py migrate`, then restart the same application against the same database. Do not run a reset command. Reload the browser to load the versioned assets. The local acceptance instance uses port **18081**, distinct from the older application.

## Verification boundaries

Physical camera capture, native printer dialogs, PostgreSQL concurrency, Safari/Firefox, production hosting, and a formal accessibility audit are not claimed as tested. Responsive Chromium checks and simulated barcode entry are not physical-device certification. Public sources and original simulation boundaries remain documented in `reference-analysis.md`. Existing fixture timestamps continue to age normally; no automatic data reset or fabricated current measurements is introduced.
