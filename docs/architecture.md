# Architecture

## Runtime and module boundaries

- `config/`: Django settings, routes, WSGI entrypoint. Environment-based database URL supports SQLite and PostgreSQL.
- `clinical/models.py`: relational model definitions and application-level immutable audit manager.
- `clinical/services.py`: role checks, object access, field validation, medication safety, explicit state transitions, and transactional derived updates.
- `clinical/views.py`: session authentication, login throttling, JSON serialization, safe exception mapping, message membership, scoped reset invocation, and protected file/QR delivery.
- `clinical/seed.py`: deterministic identities and scenario builder. Clinical timestamps are relative to seeding time.
- `clinical/middleware.py`: private/no-store responses and restricted browser capabilities.
- `templates/` and `static/`: server login/shell, original responsive CSS, client router, dialog forms, and browser scanning fallback. No frontend package manager or build step.
- `tests/`: backend/integration tests, real Chromium UI tests, and a factual JSON execution reporter.

The application intentionally uses Django templates and vanilla JavaScript. This keeps installation small, lets Django own sessions/CSRF, and avoids running a second development server. The UI loads authorized JSON snapshots and submits mutations to the service boundary. Only the optional preview preference is kept in local storage. Unsaved form entries remain in the dialog and are not mistaken for saved clinical state.

## Authorization policy

| Role | Patient visibility | Clinical actions |
|---|---|---|
| RN | Current encounter nurse assignment | Medication, vitals, assessments, specimens, notes, LDAs, images, handoff, blood, care tasks |
| Technician | Explicit care-team membership | Vitals, I/O, permitted care tasks, specimens |
| Charge RN | Own unit | RN actions, unit reassignment, task cancellation, specimen logistics |
| Phlebotomist | Explicit care-team membership | Specimen collection/logistics and specimen task management |
| Physician | Explicit care-team membership | Review, notes, messaging, simulated medication/lab orders |
| Administrator | All encounters | Demo accounts, assignment, audit/reset, operational requests; no medication/vitals/assessment rights |

All data is synthetic. This policy is deliberately simpler than a production clinical entitlements model. Patient-linked conversations require **both** conversation membership and current patient visibility. Handoff is an explicit exception: its named recipient can read the submitted SBAR snapshot and acknowledge it before assignment, without obtaining general chart access.

## Mutation consistency

1. Authenticate the session and validate CSRF.
2. Resolve the encounter through the caller's allowed queryset.
3. Enter `transaction.atomic`, lock the encounter, and recheck visibility.
4. Check action role and lock workflow records as needed.
5. Validate all inputs and transitions.
6. Save the primary clinical record, related task/history/notification, and success audit.
7. Commit, then refresh the UI from persisted state.

Medication administration uses a one-to-one schedule relation, specimens a one-to-one lab relation, and medication occurrences a unique `(order, due_at)` constraint. Verification UUIDs belong to one user and schedule, expire in five minutes, and are consumed on administration. The final write re-runs safety checks, so a previously scanned medication cannot bypass later discontinuation.

New medication/lab order submissions carry a UUID request identifier. A user-scoped receipt stores its payload fingerprint and response transactionally. Same-key identical retries return the saved response; altered payload reuse is rejected. Duplicate insert races roll back rather than producing extra orders/tasks. Other documentation entries are separate events; the UI disables pending submit buttons, but they do not all implement network-level idempotency.

SQLite serializes writes and enforces uniqueness but does not implement PostgreSQL row locks. Busy writes produce a safe 503 with recovery instructions. The PostgreSQL settings/driver are prepared; concurrent PostgreSQL execution was not exercised in this workspace.

## Error contracts

| HTTP code | Meaning | UI recovery |
|---|---|---|
| 401 | Missing/expired session | Redirect to login |
| 403 | Role/assignment rejection | Explain denial; return to allowed patients |
| 404 | Unknown workflow/resource where applicable | Refresh/open current record |
| 409 | Closed state, duplicate, expired verification, safety conflict | Inspect saved state; rescan or choose a valid occurrence |
| 422 | Missing/invalid field or unavailable referenced record | Keep dialog fields, show error, retry |
| 503 | Busy/unavailable database | Retry after checking current saved state |

Business failures are logged after the failed clinical transaction is rolled back. Audit records never contain passwords, session tokens, verification UUIDs, or image bytes. Expected validation failures use safe messages. Unhandled production errors use Django's generic response with `DEBUG=0`.

## Notes, images, and reset

Signed notes cannot be changed through the service. Draft revisions preserve prior content and addenda reference signed originals. Vital corrections append a linked observation and reason. LDA changes create audit events; full prior LDA content snapshots are not yet a separate versioned model.

Uploads require RN/charge authorization, a synthetic-content declaration, a valid PNG/JPEG under 5 MB and 16 megapixels, decoding, and re-encoding to a bounded JPEG. Files are served only after patient authorization; there is no public `/media/` route. Metadata is stripped during re-encoding. Operator-provided filesystem backup and retention remain deployment responsibilities.

Reset requires administrator role, `DEMO_MODE`, and the exact confirmation phrase. It deletes only designated synthetic patient rows and their clinical dependents, then recreates deterministic scenarios in one database transaction. Self-reference boundaries are checked before clearing demo correction/addendum links. Non-demo patients and audit history are retained. Private files are removed only after commit and only within the resolved media root. Accounts, catalog, and units are reused; non-demo account collisions are refused.

## Operational limits

There are no background workers, production clinical connections, medical decision engines, or medical hardware interfaces. Shared demo state is intentional. Public deployment requires HTTPS, a production database, persistent private storage, monitored backups, and appropriate operator controls around publicly documented demo administrator credentials.
