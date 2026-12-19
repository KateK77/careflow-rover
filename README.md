# CareFlow Rover — V3

## English evaluation records

[Read the English test definitions, detailed results, historical attempts and evidence references](docs/evaluation/english/README.md). This version preserves the original test IDs, verdicts and screenshot evidence. Historical source artifacts remain archived for provenance.


An independently implemented, mobile-first clinical EHR simulation built with Django 5.2. CareFlow connects patient review, nursing tasks, barcode verification, bedside documentation, and care-team communication through one relational database.

**Educational demonstration — synthetic patient data only. Not for clinical use.** This project is not affiliated with, certified by, or supplied by Epic. No proprietary code, artwork, or clinical-system access is included.

![CareFlow patient workspace](docs/screenshots-v3/patients-desktop.png)


## V3 and version history

Repository: [KateK77/careflow-rover](https://github.com/KateK77/careflow-rover). This mobile bedside application is separate from the earlier `careflow-ehr` application.

- [Original complete specification](description_v1.md) — V1 implementation: `3c0188af53423771cc0a8391dcda7beb1753efff`; V1 with archived specification: `646f62f`.
- [Complete Description V2](description_v2.md) — preserved second-version specification.
- [Complete Description V3](description_v3.md) — authoritative full product specification.
- [V3 validation and upgrade notes](docs/v3-validation.md).
- [V2 validation, upgrade and diagnostic notes](docs/v2-validation.md).
- [Version ledger](docs/version-history.md).

V2 adds typed patient filtering in Brain, a discoverable demo clinician selector, persistent full account identity, distinct device assessment/removal with history, deterministic observation correction presentation, task titles/reasons in history, conversation deep links and notification targeting, and a dedicated mobile conversation view. Clinical action buttons use stronger borders and contrasting surfaces. Core chart tabs and a secondary menu keep bedside navigation compact.

V3 hides zero notification badges, identifies notification conversations with authorization checks, groups chat by date, provides actionable chat empty states, attributes task history to its actor, separates observation correction details from measurement time, dates heart-rate trends, and excludes unavailable medication orders from actionable views while preserving history.

The final local V3 run executed **107 tests: 85 backend/integration and 22 Chromium browser tests; all passed**, with no failures, errors, or skips. All 32 existing clinical data tables compared equal to the pre-upgrade backup; 224 existing audit rows were retained. V1/V2 specifications, implementation history, reports, and screenshots remain available. V3 requires no schema migration or data reset.

For an existing installation, back up the database and private media, run `python manage.py migrate`, and restart the server. **Do not reset or reseed existing records to upgrade.** The local acceptance server uses port **18081**.

## What works

- Six authenticated roles with server-side action and patient-assignment checks. Administrators do not inherit clinical medication privileges.
- Assigned/unit patient lists; name/MRN/room search, unit/nurse filters, sorting, chart summary, care team, lab results, and encounter timeline.
- Nursing Brain with due/overdue states, filters, documented transitions, reasons, and task history.
- MAR with patient/product verification, dose/route/order/allergy checks, five-minute verification expiry, explicit confirmation, held/refused/not-given dispositions, and PRN reassessment tasks.
- Atomic administration → MAR → Brain → timeline → audit updates. Database uniqueness prevents duplicate scheduled administrations and specimen collections. New order retries use idempotency receipts.
- Vitals, chronological history, heart-rate trend, append-only corrections, structured nursing assessments, pain follow-up, intake/output totals, and demonstration warning notifications.
- Specimen identity verification, collection start, printable QR label, label matching, collection documentation, and specimen logistics states.
- Persistent participant-scoped chat, team conversations, patient context, read receipts, availability, and in-app notifications. Chat refreshes every 10 seconds while open, preserving unsent text.
- Draft/signed notes, revision history, addenda, structured SBAR submission and acknowledgment, LDA assessment/removal, and private synthetic image uploads.
- Optional blood workflow with a synthetic compatibility flag, **two different authenticated users**, baseline/monitoring observations, completion, and simulated reaction reporting.
- Transport/cleaning requests, nurse reassignment, demo account activation, searchable audit history, and explicitly confirmed scoped reset.
- Responsive desktop/mobile navigation, deep links, mobile preview shell, meaningful control names, validation recovery, and success messages.

## Run locally

Python 3.12–3.14 is recommended; this build was exercised with Python 3.14 and Django 5.2.19. No JavaScript build step, paid provider, or external database is required for local use.

From this project directory in **PowerShell**:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:18081
```

On **macOS/Linux**:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_demo
.venv/bin/python manage.py runserver 127.0.0.1:18081
```

Open **http://127.0.0.1:18081**. The health endpoint is `/health/`. `seed_demo` is idempotent: it does not reset an existing dataset. SQLite, generated development secrets, private media, and collected static files are ignored by Git.

The build workspace also contains a ready virtual environment at `../../work/.venv`; in this original workspace, the immediate startup command is:

```powershell
..\..\work\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:18081
```

`.env.example` documents environment variables; **it is not automatically loaded**. Export values in the shell or configure them in your hosting environment.

## Demo accounts

Dedicated public simulation password: **`CareFlow-Demo!2026`**. These accounts have no connection to any existing private application. Production secrets must be different.

| Username | Role | Main capabilities |
|---|---|---|
| `nurse.demo` | Registered nurse, Sarah Miller | Eight assigned patients, MAR, documentation, specimens, handoff |
| `assistant.demo` | Patient care technician | Assigned patients, vitals, I/O, care tasks, specimens; no medication administration |
| `charge.demo` | Charge nurse, Morgan Taylor | Medical-Surgical unit, reassignment, nursing workflows, second blood verifier |
| `phlebotomist.demo` | Phlebotomist | Assigned patients/specimens; no medication administration |
| `physician.demo` | Physician, Audrey Lee | Assigned care-team charts, notes, messaging, simulated medication/lab orders |
| `admin.demo` | Administrator | Demo account status, assignment, audit, and reset; no clinical administration |

Additional identities include `nurse01.demo`–`nurse11.demo`, `assistant1.demo`–`assistant3.demo`, `physician1.demo`–`physician2.demo`, `phlebotomist1.demo`, and `charge1.demo`, with the same demo password. Incoming SBAR recipients can see their handoff snapshot before receiving a patient assignment; acknowledgment does not itself reassign a patient.

## Reproducible demo tour

1. Log in as `nurse.demo`; open Emily Carter (`SYN-10027`, room 412B).
2. Review the summary; open MAR → Azithromycin → **Verify & administer**.
3. Try a wrong patient or medication barcode. Observe the server validation failure without losing the form.
4. Select the correct demo barcodes, verify safety checks, and confirm the simulated administration. Inspect the completed Brain task and timeline. Refresh and log in again to verify persistence.
5. Record vitals. Open Orders & labs and collect the pending CBC; try the wrong specimen label before using the correct one.
6. Send a care-team message, sign a draft note, and prepare an SBAR for `nurse01.demo`. Sign in as that recipient and acknowledge it under More → Shift handoff.
7. Use `charge.demo` for reassignment or independent blood verification. Use `admin.demo` to inspect audit events.

### Deterministic safety fixtures

| Identifier | Scenario |
|---|---|
| `SYN-10027` | Emily Carter: Penicillin allergy / Amoxicillin conflict, discontinued Albuterol, overdue Azithromycin, abnormal seed vitals, active CBC, pending handoff, blood product `BLD-SYN-001` |
| `PAT-SYN-10027` | Emily's wristband; print its QR from the chart |
| `MED-SYN-AZITHROMYCIN-500` | Emily's matching Azithromycin product |
| `SPC-SYN-10027-1` | Pending CBC specimen label |
| `SPC-SYN-10027-2` | Already-collected/resulted lab; duplicate scenario |
| `SYN-10028` | James Wilson: insulin requiring an assessment; incompatible blood fixture |
| `PAT-SYN-10028` | Valid identifier for a different patient; fails when Emily is selected |
| `MED-SYN-WRONG`, `PAT-SYN-WRONG` | Explicit mismatch fixtures |
| Acetaminophen on assigned patients | PRN indication/assessment and follow-up task |

Encounter and order primary keys can change after reset. Discover fixtures by MRN, product name, and visible labels rather than assuming database IDs. No CUA backdoor is provided.

## Dataset and schema

The seed creates **40 patients, 3 units, 12 nurses, 4 assistants, 3 physicians, 2 phlebotomists, 2 charge nurses, 1 administrator, 200 medication orders, 300 historical administrations, 200 observation sets, 440 tasks, 80 lab orders, 40 collections, 50 messages, 40 signed notes, and 20 handoffs**. Ten synthetic clinical scenarios provide coherent grouping; the dosing and scheduling examples are not clinical guidance.

There are 30 domain model tables, plus Django authentication/session and automatically generated relationship tables. [Database schema](docs/database-schema.md) describes the relations. Vital values and assessment findings use validated JSON within relational encounter/user records rather than a separate table per measurement.

## Architecture

```text
Django templates + original CSS + vanilla JavaScript
                       ↓ session + CSRF
           JSON views / object authorization
                       ↓
       Central transactional workflow services
                       ↓
 SQLite (local) / PostgreSQL (deployment configuration)
  Clinical records + task history + append-only audit
```

The browser is a presentation layer. Essential state lives in Django models, and role controls are enforced again on every server mutation. A thin JavaScript router preserves deep links without full-page navigation. [Architecture](docs/architecture.md) and [workflows](docs/workflows.md) explain the boundaries and state transitions.

## Tests

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe manage.py test tests --testrunner tests.runner.ReportRunner --verbosity 2
```

For backend-only execution use `manage.py test tests.test_workflows`. Browser tests start their own local server and isolated migrated test database. They do not mutate the working demo database. See [testing and reproducibility](docs/testing.md) and the generated [execution result](docs/test-results-v3.json). Tests are counted as passed only when actually executed.

## Screenshots

- [Desktop patient list](docs/screenshots-v3/patients-desktop.png)
- [Mobile patient list](docs/screenshots-v3/patients-mobile.png)
- [Patient summary](docs/screenshots-v3/patient-summary.png)
- [Medication verification](docs/screenshots-v3/medication-verification.png)

These are browser captures of the working application, not design mockups.

## Reset and deployment

As `admin.demo`, use More → Administration → Reset synthetic data, then type **`RESET SYNTHETIC DATA`**. Only designated demo patient records and their clinical dependents are replaced. Staff, shared product catalog, non-demo patients, and old audit events remain. Media deletion is bounded to the private media directory. Reset is disabled when `DEMO_MODE=0` and is transactional. It never drops migrations or flushes the database.

[Deployment instructions](docs/deployment.md) cover PostgreSQL, environment secrets, HTTPS, private media, static assets, Docker, and persistence. The Docker configuration is provided for portability; no hosting service has been provisioned or deployed.

## Known limits and outstanding work

- This is a substantial functional simulation, not a feature-complete enterprise EHR or an exact reproduction of proprietary Epic behavior.
- Camera decoding depends on browser `BarcodeDetector` support and camera permissions. QR images and manual/demo scanning work independently; physical camera/device scanning was not tested here.
- Peripheral pump/device integration is represented only by LDA documentation and rate-based medication records. There is no hardware connection, pump protocol, native push, voice calling, or e-signature integration.
- The application shares one demo dataset across visitors. Per-visitor isolated sandboxes and automatic periodic restoration are not implemented.
- Orders create a single current actionable occurrence. Existing seed history and occurrences support MAR demonstration; a background scheduler for indefinite recurring medication occurrences is not implemented.
- Fluid “shift” totals use a rolling 12-hour window, explicitly labeled, rather than a configurable shift calendar. Vital trends currently graph heart rate; all observations remain tabulated.
- Configurable warning cutoffs are demonstration rules, not patient-specific decision support. Blood compatibility is a supplied synthetic flag.
- Broad chart review is available to each role's assigned patients; a field-by-field least-privilege clinical information policy is not modeled.
- Append-only audit is enforced at application/model boundaries, not protected against privileged database administrators. Device events now retain assessment/removal content, actor, and status; note/vital corrections have explicit content history.
- SQLite is for local/single-instance demonstrations; PostgreSQL concurrency and multi-browser-engine behavior remain unverified. No formal security, accessibility, clinical, or CUA certification is claimed.

## GitHub history

The dedicated remote is [KateK77/careflow-rover](https://github.com/KateK77/careflow-rover). V1 source history, the archived original specification, and V2 changes share one continuous history. The older `careflow-ehr` repository is independent.

For subsequent authorized iterations, inspect `git remote -v`, commit the complete specification and implementation, and run `git push origin main`. Verify the remote SHA with `git ls-remote origin refs/heads/main`. Never force-push or replace the historical versions. Database files, credentials, private media and local backups remain outside Git.

## Public reference research

[Reference analysis](docs/reference-analysis.md) distinguishes publicly confirmed workflows, institution-specific features, simulation assumptions, inaccessible references, and portfolio additions. Original branding and assets are used throughout.
