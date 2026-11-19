# Database schema

Run `python manage.py migrate` to apply tracked migrations. `0001_initial` creates the domain schema; `0002_mutationreceipt` adds user-scoped order retry protection; `0003_conversation_is_demo` scopes general demo-conversation reset. Timestamps use Django timezone-aware UTC storage with local presentation. Model foreign keys preserve encounter, actor, order, and patient relationships.

## Tables

| Domain model | Main relations / purpose |
|---|---|
| Unit | Named clinical unit |
| Profile | One Django User; role, unit, availability, demo marker |
| Patient | Unique MRN, identity, synthetic marker, histories |
| Encounter | Patient, unit, attending, assigned nurse, many-to-many care team, diagnosis/status |
| Allergy | Patient; substance, reaction, severity |
| Medication | Unique synthetic product barcode; generic name, route, unit, allergen |
| MedicationOrder | Encounter, product, prescriber, dose, PRN/assessment policy, validity window |
| MedicationSchedule | Order + due timestamp unique; occurrence status |
| Verification | UUID; occurrence, actor, exact barcodes, expiry, consumed flag |
| MedicationAdministration | One per occurrence; actor, dose/route/status/assessment/reason/time |
| Task | Encounter; optional unique medication occurrence; unique optional source key |
| TaskHistory | Task, actor, state, reason, timestamp |
| VitalObservation | Encounter/actor; validated measurement map; optional unique corrected-record link |
| Flowsheet | Encounter/actor; category and structured finding map |
| IntakeOutput | Encounter/actor; direction, subtype, positive volume, measurement time |
| LaboratoryOrder | Encounter/prescriber; test, type, instructions, unique label, task, status/result |
| SpecimenCollection | One per laboratory order; collector, site, both verified identifiers |
| Note | Encounter/author; draft/signed, time/signature, optional parent addendum |
| NoteRevision | Prior draft content, note, actor, timestamp |
| Handoff | Encounter, original author, recipient, SBAR, submission/acknowledgment timestamps |
| LineDrainAirway | Encounter, type/location/assessment/status, placement/removal |
| ClinicalImage | Encounter/author; private image path and description |
| Conversation | Optional encounter, explicit demo marker, many-to-many participants |
| Message | Conversation/sender; body/time and many-to-many read users |
| Notification | Recipient/optional encounter; category, priority, destination, unique event key, read time |
| BloodOrder | Encounter; synthetic product/compatibility, independent verifiers, state/times/reaction |
| OperationalRequest | Encounter; transport/cleaning, origin/destination, staff, priority/state/times |
| AuditEvent | Actor/role; action, snapshot encounter ID, target identity, outcome, metadata, correlation/time |
| LoginAttempt | Hashed username/address bucket, failures and timestamp |
| MutationReceipt | Unique `(key, actor)`; payload hash, stored response, timestamp |

Django adds user, group, permission, content-type, migration, and session tables. Automatic join tables represent encounter care teams, conversation participants, and message read users. No clinical record is kept only in a browser data structure.

## Constraints and indexes

- Unique patient MRN, product barcode, specimen label, optional task source key, and notification event key.
- Unique scheduled occurrence per order/time; one administration per occurrence; one collection per laboratory order; one direct correction per vital record.
- Unique user/request UUID for order creation retries.
- Brain index on encounter/status/due time; audit timestamp index; foreign-key indexes supplied by Django.
- Actor references use `PROTECT` for clinical provenance. Patient/encounter-owned records use cascading ownership for explicitly scoped synthetic reset.
- Audit retains encounter identifiers as snapshots rather than cascading foreign keys so reset cannot erase accountability. Audit is append-only through the application manager and model methods; privileged database SQL is outside that boundary.

## Deliberate simplifications

Diagnosis/problems/history are structured encounter/patient attributes rather than an external terminology catalog. Observation sets retain units in the UI/service schema; they are not FHIR resources. Lab results are demonstration result text, not an analyzer interface. Blood administration lives with its single synthetic product order. Shift dates and generic transport staff are not separate scheduling systems. These refinements keep the functional workflows cohesive without implying production interoperability.

## V2 device events

Migration 0004 adds `DeviceEvent` with device, nullable legacy actor, action, assessment, status, and timestamp. Existing devices receive explicitly labeled legacy snapshots. New placements, assessments, and removals append events transactionally. Existing records are not rewritten. Vital correction ordering uses measurement time, documentation time, and primary key; original values remain immutable.
