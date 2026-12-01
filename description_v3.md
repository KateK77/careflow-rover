# Description V3 — CareFlow Rover Mobile Clinical EHR

## 0. Mission

This specification defines the complete independently implemented CareFlow Rover application, its clinical simulation workflows, interfaces, data integrity, and verification requirements.

Build a comprehensive, high-fidelity, independently implemented, Epic Rover-inspired mobile clinical electronic health record application.

The application must reproduce the essential user experience, clinical workflow concepts, navigation patterns, and stateful behavior of a real mobile nursing EHR.

The goal is to create a functional healthcare software demonstration suitable for:

- AI engineering and software engineering portfolios
- Healthcare AI research
- Clinical workflow simulation
- End-to-end automated testing
- Computer Use Agent (CUA) evaluation
- Human usability testing
- Long-term public demonstration

This is NOT a static UI mockup.

This must be a functioning, database-backed application with realistic clinical workflows, role-based access control, persistent records, and complete user interactions.

The software must run locally and be suitable for eventual public deployment using synthetic data.

### Important constraints

1. This is an independent educational replica, not an official Epic product.
2. Do not claim Epic affiliation or certification.
3. Do not copy proprietary source code, protected assets, branding, or confidential documentation.
4. Use original branding such as "CareFlow Rover" while recreating comparable workflow functionality.
5. Use synthetic patient information exclusively.
6. Do not connect to production clinical systems.
7. Do not implement real medication dispensing, clinical orders to external systems, or actual patient treatment.
8. All clinical actions must remain simulations.
9. Avoid inventing unsupported proprietary Epic behavior. Implement a reasonable documented clinical workflow simulation when details are unavailable.

## 1. Research and Reference Requirements

Before implementation, inspect publicly accessible sources describing Epic Rover and its clinical workflows.

Reference sources:

- https://apps.apple.com/us/app/epic-rover/id583359867
- https://play.google.com/store/apps/details?id=com.epic.rover
- https://epicsupport.sites.uiowa.edu/epic-resources/rover
- https://www.uchealth.org/employees/epic-rover-configurator/
- https://www.geisinger.org/healthcare-professionals/mobile-apps

Research the following:

- Mobile patient lists
- Clinical chart review
- Nursing task management
- Medication administration records
- Barcode medication administration
- Bedside documentation
- Vital signs and flowsheets
- Intake and output
- Specimen collection
- Secure messaging
- Notifications
- Nursing handoff
- Clinical image capture
- Blood product verification
- Peripheral device workflows

Do not rely on visual screenshots alone.

Understand the workflows, required data, state transitions, validation rules, error states, and expected user interactions.

If a reference is inaccessible, document that limitation and continue using verified public material and reasonable clinical simulation assumptions.

Create `docs/reference-analysis.md` documenting:

1. Confirmed Rover features
2. Institution-dependent functionality
3. Features modeled through reasonable simulation
4. Additional portfolio-specific functionality
5. Relevant public reference URLs

## 2. Technology Architecture

Build a full-stack, mobile-first web application.

Preferred stack:

Backend:
- Python
- Django 5.2
- Django ORM
- Django authentication
- SQLite for local development
- PostgreSQL-compatible production configuration

Frontend:
- Django templates or a modern frontend framework if justified
- HTML5
- CSS
- JavaScript
- Mobile-first responsive design
- Accessible interactive controls
- Modern clinical application design system

Testing:
- Django TestCase / pytest
- Playwright
- Browser-based end-to-end testing
- Automated accessibility checks where feasible

Additional libraries may be used when justified.

### Architecture requirements

- Clear separation of application modules
- Persistent relational database
- Server-side authorization
- Explicit clinical state machines
- Database transactions for critical workflows
- Audit trail for clinical modifications
- Centralized validation
- Reusable UI components
- Documented development setup
- Synthetic-data fixtures
- Reproducible test environment

Do not store essential workflow state only in browser memory.

The application should support development on Windows with PowerShell.

Provide cross-platform setup commands where practical.

### Repository and version continuity

CareFlow Rover is a separate application from the earlier Epic-inspired careflow-ehr application. Maintain its own repository and complete existing Git history. Preserve the initial implementation and the original specification in description_v1.md; preserve the complete second specification as description_v2.md and version this complete specification as description_v3.md. Continue from the existing local Rover repository. Publish all three versions and implementation history to its dedicated GitHub destination; do not combine it with careflow-ehr or force-push. Verify repository identity, push outcome, and exact remote commit before reporting publication.

Preserve existing synthetic records, uploaded images, signed documentation, audit events, and assignments during upgrades. Back up the local database before migrations. Do not reset fixtures during an upgrade or silently alter historical clinical values to match test examples.

## 3. Application Navigation

Implement the application using a responsive mobile-first layout.

### Mobile navigation

Use a smartphone-style interface with:

- Header
- Patient identification area
- Main content
- Context-sensitive actions
- Bottom navigation
- Floating or fixed action controls where appropriate

Suggested main navigation:

1. Patients
2. Brain
3. Scan
4. Chat
5. More

Within a patient chart:

1. Summary
2. MAR
3. Flowsheets
4. Orders
5. More

Support back navigation, nested navigation, deep links, and refresh persistence.

### Desktop presentation

The application must remain usable on desktop browsers.

Implement an optional mobile-device preview shell for portfolio demonstrations.

The user should be able to switch between:

- Mobile Preview
- Full Browser Layout

Use responsive CSS without requiring a physical smartphone.

Support viewport widths approximately:

- 375px
- 390px
- 430px
- 768px
- 1280px

Every important workflow must remain accessible at smaller widths.

### Bedside navigation and identity

The product must have a distinct Rover bedside workflow identity rather than a generic financial or administrative dashboard. Prioritize the patient worklist, next nursing tasks, barcode verification, and documentation. Use compact clinical rows, persistent patient context, a compact navigation rail on wide screens, and bottom navigation on narrow screens. Keep primary chart sections directly available and group secondary chart workflows under a labeled More control on small screens instead of requiring a long horizontal hunt. Preserve deep links and every existing workflow.

Always display the authenticated clinician's full name, role, and username at all supported widths and in Mobile Preview. Distinguish this identity from the patient's Assigned nurse. Keep Sign out accessible. Show a concise explanation of role-limited clinical actions when those actions are unavailable.

## 4. Visual Design Requirements

Create a polished healthcare mobile application interface inspired by modern enterprise clinical systems.

Design principles:

- High information density without visual clutter
- Clear patient identification
- Consistent spacing
- Readable clinical typography
- Touch-friendly controls
- High-contrast clinical warnings
- Minimal visual distractions
- Fast navigation
- Strong separation between read-only information and actionable controls

Suggested visual language:

Primary color:
- Clinical blue

Secondary:
- Teal

Success:
- Green

Warning:
- Amber

Critical:
- Red

Neutral:
- Gray and white

Use color alongside text and icons. Never rely on color alone to communicate medication errors or clinical alerts.

### Components

Implement reusable components for:

- Patient cards
- Patient headers
- Status badges
- Medication rows
- Task cards
- Timeline entries
- Clinical alert banners
- Tab navigation
- Bottom navigation
- Modal confirmations
- Scanning interface
- Structured forms
- Numeric vital sign inputs
- Notifications
- Loading indicators
- Empty states
- Error screens
- Success confirmations

Do not leave any visible primary button nonfunctional.

### Action affordances

All actions must be visibly distinguishable from read-only content. Use consistent contrasting backgrounds, visible borders, readable labels, keyboard focus rings, and touch targets of at least 44 CSS pixels. Primary actions use solid clinical blue; secondary actions use a contrasting tinted surface and strong border. Destructive and reaction-reporting actions use explicit warning text and styling, not color alone. This applies throughout the application, including Document I/O, Assessment, Edit draft, Revision history, Add addendum, Record monitoring vitals, Complete, Report reaction, and Change nurse assignment. Maintain clear primary/secondary hierarchy without converting every action to a primary button.

## 5. Authentication and Clinical Roles

Implement secure application authentication.

### Roles

#### Registered Nurse

Permissions:

- View assigned patients
- Review patient charts
- Record vital signs
- Document nursing assessments
- Perform simulated medication administration
- Perform specimen collection
- Manage nursing tasks
- Send secure messages
- Complete nursing handoff

#### Nursing Assistant / Patient Care Technician

Permissions:

- View assigned patients
- Record permitted vital signs
- Record intake and output
- Complete assigned care tasks
- Collect specimens when permitted
- View relevant clinical information

Must not administer medications.

#### Charge Nurse

Permissions:

- View unit-level patients
- Assign nurses
- Manage unit worklists
- Review outstanding tasks
- Perform authorized nursing workflows

#### Phlebotomist

Permissions:

- View assigned specimen collection tasks
- Verify patient identity
- Collect specimens
- Record collection details
- Print or simulate specimen labels

#### Physician

Permissions:

- Review patient chart
- Review clinical documentation
- Review medication and laboratory information
- Send secure messages
- Create or update simulated orders when authorized

#### Administrator

Permissions:

- Manage demo users
- Manage simulated unit assignments
- Review audit logs
- Inspect application settings
- Reset synthetic demonstration data

Administrators should not automatically receive unrestricted clinical action permissions.

### Authentication features

Implement:

- Username/password sign-in
- Logout
- Authenticated sessions
- Role-based navigation
- Server-enforced authorization
- Account status checks
- Session expiration
- Redirect to login when unauthorized
- Clear errors for invalid credentials

### Demo credentials

Generate publicly shareable demo accounts.

Do not use credentials from existing private applications.

Provide demo accounts in the README:

- nurse.demo
- assistant.demo
- charge.demo
- phlebotomist.demo
- physician.demo
- admin.demo

Generate dedicated demo passwords.

Display role descriptions on the demo login screen.

Ensure the published demo environment has no real credentials or patient information.

### Demo identity selection

Preserve the demo role-card login experience and concise role explanations. Cards fill credentials; Sign in establishes the session. Provide a discoverable selector for additional active dedicated demo clinicians within each role, showing full name and username, including Jordan Nurse01 (nurse01.demo). Do not expose non-demo identities on the public login screen. Use the same explicit account identity in handoff and independent blood-verification guidance.

## 6. Patient List Management

Create a complete mobile patient list.

### Patient information

Each patient list entry must display:

- Patient name
- Medical record number
- Age
- Sex
- Room
- Bed
- Hospital unit
- Primary diagnosis
- Attending physician
- Assigned nurse
- Admission date
- Relevant clinical warnings
- Outstanding task count

Example:

Patient: Emily Carter

MRN: SYN-10027

Age: 68

Room: 412B

Unit: Medical-Surgical

Primary Diagnosis: Community-Acquired Pneumonia

Assigned Nurse: Sarah Miller, RN

Allergy: Penicillin

Pending Tasks: 4

### Patient list operations

Support:

- View assigned patients
- View unit patients based on role
- Search by patient name
- Search by MRN
- Search by room
- Filter by unit
- Filter by assigned nurse
- Sort by room
- Sort by patient name
- View admission status
- Open patient chart
- Refresh patient list
- Display task indicators
- Display critical alerts

### Patient assignment

Charge nurses must be able to:

- Assign patients to nurses
- Reassign patients
- View assignments by unit
- Review unassigned patients

Record all changes in the audit log.

Assignments must affect downstream patient list visibility.

## 7. Patient Chart and Clinical Summary

Selecting a patient opens a mobile chart.

The patient header should remain recognizable across major sections.

### Patient header

Display:

- Patient name
- MRN
- DOB
- Age
- Room
- Bed
- Encounter status
- Admission date
- Allergies
- Code status where available

### Clinical summary

Include:

1. Chief complaint
2. Admission diagnosis
3. Active problems
4. Medical history
5. Surgical history
6. Allergies
7. Current medications
8. Recent vital signs
9. Recent laboratory results
10. Active orders
11. Care team
12. Nursing observations
13. Recent notes
14. Intake/output summary

### Clinical timeline

Show chronological events such as:

- Admission
- New medication order
- Medication administration
- Vital sign documentation
- Laboratory collection
- Laboratory results
- Nursing note
- Clinical alert
- Care team message

Each event should contain:

- Event type
- Timestamp
- Responsible user
- Relevant clinical information
- Linked patient encounter

Provide appropriate sorting and filters.

## 8. Nursing Brain and Worklist

Implement a task-focused nursing workspace inspired by the concept of a Nurse Brain.

This is one of the application's most important modules.

### Brain overview

Display nursing tasks organized by:

- Assigned patient
- Time
- Task category
- Priority
- Completion status

Suggested timeline:

- 07:00
- 08:00
- 09:00
- 10:00
- 11:00
- 12:00
- 13:00
- 14:00
- 15:00
- 16:00
- 17:00
- 18:00
- 19:00

### Task types

Include:

- Scheduled medication
- PRN reassessment
- Vital signs
- Blood glucose check
- Laboratory collection
- Patient assessment
- Intake/output documentation
- Wound assessment
- Patient education
- IV assessment
- Handoff preparation

### Task states

Use explicit states:

- Scheduled
- Due Soon
- Due
- Overdue
- In Progress
- Completed
- Deferred
- Cancelled

### Task operations

Support:

- View all assigned tasks
- Filter by patient
- Filter by priority
- Filter by status
- Start a task
- Complete a task
- Document a task
- Defer a task with a reason
- View task history

Tasks should be linked to their originating orders or documentation requirements.

### Automatic task updates

When a medication is administered, update the corresponding medication task.

When vital signs are documented, update the relevant vital-sign task.

When a laboratory specimen is collected, update the specimen collection task.

When a new simulated order creates an actionable requirement, generate the corresponding task.

Avoid task duplication when operations are retried.

### Worklist search and task context

The patient filter must accept typed names and partial names, case-insensitively, and work together with status, priority, and category filters. Provide an obvious way to clear the patient query and view all patients. Task management and Task history must display the task title, category, and patient identity so similarly timed tasks cannot be confused. Preserve supplied documentation reasons for all transitions, including In Progress, and retain prior transition history.

### Task event attribution

Each Task history event must display the task title and category, patient identity, recorded status, full date and time, and responsible staff name and role. Preserve the exact recorded reason and identify the linked workflow without inventing missing historical details. Resolve recorded actors even when their account is inactive. Distinguish current derived availability from historical transitions. Pending task counts, Brain filters, and handoff context must exclude medication occurrences whose orders are discontinued, cancelled, expired, or not yet valid. Preserve their stored states and history for inspection through All statuses.

## 9. Medication Administration Record (MAR)

Implement a detailed medication administration module.

This is the highest-priority clinical interaction workflow.

### Medication overview

For each active order, show:

- Medication name
- Generic name where relevant
- Dose
- Dose unit
- Route
- Frequency
- Scheduled time
- Order start/end dates
- Ordering clinician
- Order status
- Administration history

Example:

Medication: Acetaminophen

Dose: 650 mg

Route: PO

Frequency: Every 6 hours as needed

Status: Active

### Medication categories

Support simulated:

- Oral medication
- Intravenous medication
- Subcutaneous injection
- Intramuscular injection
- Topical medication
- Inhaled medication
- PRN medication
- Continuous infusion

### MAR status

Implement:

- Scheduled
- Due
- Overdue
- Administered
- Held
- Refused
- Not Given
- Cancelled

### Medication administration workflow

1. Select patient.
2. Open MAR.
3. Select due medication.
4. Begin administration workflow.
5. Verify patient identity.
6. Scan medication barcode.
7. Validate medication and order.
8. Review safety checks.
9. Enter administration details.
10. Confirm simulated administration.
11. Save the administration record.
12. Update MAR.
13. Update nursing Brain.
14. Append audit event.

### Safety validation

Include simulated checks for:

- Correct patient
- Correct medication
- Correct dose
- Correct route
- Correct scheduled administration
- Allergies
- Expired orders
- Discontinued medications
- Duplicate administration
- Missing required documentation
- Medication barcode mismatch

For clinically significant mismatches, block normal completion.

Any simulated override must have explicit, role-appropriate authorization and a documented reason.

Do not silently bypass safety checks.

### Administration documentation

Record:

- Medication order ID
- Patient ID
- Encounter ID
- Administering user
- Actual dose
- Route
- Administration time
- Administration status
- Verification method
- Notes
- Reason if held or refused
- Created timestamp

### PRN medication

Support:

- PRN indication
- Relevant assessment
- Administration event
- Reassessment task
- Follow-up documentation

### Important behavior

The frontend must not directly mark a medication as administered without passing backend validations.

Database writes should be transactional.

Prevent accidental duplicate administration on double-click, browser retry, or repeated submission.

### Current order availability and history

Open occurrences and PRN medications must show only undocumented Scheduled occurrences on currently valid Active orders. Derive availability from order status and start/end times on the server. A discontinued or cancelled order must not appear as an actionable overdue medication; an expired order must be clearly labeled Expired and a future order Not started. All records & history must retain those occurrences, original scheduled time, stored occurrence status, and any recorded administration or disposition. Completed administrations retain their recorded result even when the parent order subsequently ends. Hide administration and disposition controls for unavailable occurrences, enforce the same restrictions server-side, and preserve existing barcode, timing, allergy, dose, route, role, and assignment checks. Deriving current availability must never rewrite historical records or extend orders automatically.

## 10. Barcode Medication Administration

Create an interactive bedside barcode scanning workflow.

This must work in a browser without dedicated scanning hardware.

### Scanning modes

Implement:

1. Camera barcode scanning, when supported
2. Simulated barcode scanning
3. Manual barcode entry for demonstration
4. Test-friendly barcode selection

### Patient barcode

Generate a synthetic patient wristband barcode.

Use a deterministic synthetic identifier.

Example:

PAT-SYN-10027

### Medication barcode

Create synthetic medication barcodes.

Example:

MED-SYN-ACET-650

Maintain a database mapping barcode identifiers to medication products.

### Verification workflow

A successful workflow requires:

1. Correct patient selected
2. Patient wristband verified
3. Medication barcode scanned
4. Medication order matched
5. Dose and route validated
6. Safety checks passed
7. Administration confirmed

### Scanning errors

Support:

- Wrong patient
- Wrong medication
- Unknown barcode
- Invalid barcode
- Medication not ordered
- Dose mismatch
- Route mismatch
- Discontinued order
- Duplicate administration
- Expired verification session

Each error must have a clear message and recovery path.

Example:

"Patient barcode does not match the currently selected patient. Administration cannot continue."

### Barcode interface

Include:

- Camera view or simulation area
- Scan button
- Patient verification status
- Medication verification status
- Clear warning messages
- Retry button
- Cancel button
- Confirmation step

Do not simulate successful scanning automatically when the scanned barcode is incorrect.

## 11. Nursing Flowsheets

Implement structured clinical documentation.

### Vital signs

Include:

- Heart rate
- Systolic blood pressure
- Diastolic blood pressure
- Respiratory rate
- Temperature
- Oxygen saturation
- Oxygen delivery method
- Oxygen flow rate
- Pain score
- Weight
- Height

Each observation must store:

- Patient
- Encounter
- Observation type
- Value
- Unit
- Measurement time
- Documentation time
- Documenting user

### Documentation features

Support:

- Enter new measurements
- View previous measurements
- Edit using authorized correction workflows
- View trends
- View values chronologically
- Add notes
- Identify missing required fields
- Display abnormal observations

Use configurable demonstration warning thresholds.

Do not claim that generic thresholds are appropriate for every real patient.

### Pain assessment

Include:

- Pain score 0–10
- Pain location
- Pain quality
- Pain intervention
- Reassessment time
- Reassessment findings

### Intake and Output

Implement:

Intake:
- Oral fluids
- IV fluids
- Enteral feeding
- Other intake

Output:
- Urine
- Emesis
- Drain output
- Other output

Display:

- Shift totals
- 24-hour totals
- Net fluid balance

### Assessment categories

Add:

- Neurological
- Cardiovascular
- Respiratory
- Gastrointestinal
- Genitourinary
- Skin
- Mobility
- Fall risk
- Wound assessment

Use structured forms appropriate for demonstration rather than unrestricted free-text-only documentation.

### Observation correction integrity

Authorized nurses correct observations using an explicit Correct workflow, prefilled with original values and a required reason. Preserve the original record and append a linked correction with actor and documentation timestamp. Preserve measurement time unless explicitly corrected; use deterministic ordering when measurement timestamps coincide. Mark superseded observations as corrected, display correction reasons and links, and calculate current observations and trends from non-superseded records. Correcting an older measurement must not replace a genuinely newer measurement in the latest summary. Correcting the latest heart rate from 84 to 86 must display 86 immediately and after refresh in Summary and Flowsheets while retaining the original 84 in history. Subsequent corrections form an immutable chain. Reject stale or duplicate corrections without overwriting records.

Successful correction feedback must identify the saved observation; invalid submissions must remain in the form with visible errors and preserved input. Tests must exercise the real browser form, backend persistence, summary, trend, history, and refresh, rather than only an API response.

### Observation history presentation

Separate measurement timestamps and numeric values from correction and documentation metadata. Provide a clearly labeled, accessible Record details disclosure for every observation, containing its record identifier, responsible clinician, full documentation date/time, and correction reason and predecessor identifier when applicable. Identify superseded observations and the replacing record; retain explicit links between correction records. On narrow displays keep the numerical history scrollable within its panel without page-wide overflow. Current values and the trend must continue to use only effective, non-superseded measurements. Heart-rate trend points must show both measurement date and time, with an accessible full timestamp including the year; documentation dates must not replace measurement dates.

## 12. Laboratory Specimen Collection

Build a complete bedside specimen collection workflow.

### Specimen task data

Each collection order should include:

- Patient
- Encounter
- Order identifier
- Test name
- Specimen type
- Collection priority
- Collection instructions
- Collection status
- Ordering clinician

### Specimen types

Include:

- Blood
- Urine
- Swab
- Stool

### Collection workflow

1. Open specimen task.
2. Verify patient.
3. Review specimen requirements.
4. Start collection.
5. Enter collection details.
6. Generate specimen identifier.
7. Generate printable synthetic label.
8. Verify label barcode.
9. Confirm collection.
10. Update specimen state.
11. Update laboratory worklist.
12. Complete related nursing task.

### Status model

- Ordered
- Awaiting Collection
- Collection In Progress
- Collected
- In Transit
- Received
- Rejected
- Resulted
- Cancelled

Provide clear rules for which roles may perform each transition.

### Label simulation

Create printable labels containing:

- Patient identifier
- Patient name
- Specimen ID
- Test name
- Collection timestamp
- Barcode

All labels must clearly indicate synthetic/demo data.

## 13. Secure Clinical Chat

Implement simulated secure messaging.

### Features

- Conversation list
- One-to-one messaging
- Team conversations
- Patient-context messaging
- Unread message count
- Message timestamps
- Read status
- User presence or availability status
- Search conversations
- Notifications

### Clinical message example

Nurse:

"Dr. Lee, the patient's latest blood pressure is 92/58. Would you like to review?"

Physician:

"Thanks. I will review the chart."

### Requirements

Messages must persist in the database.

Users may only access conversations they are authorized to view.

Messages linked to patients must respect patient access controls.

Provide message delivery and read states.

Use polling or another documented mechanism for timely updates.

Do not require paid external messaging providers.

Avoid displaying sensitive message content in browser notification previews.

### Responsive conversation navigation

On phones, narrow windows, and Mobile Preview, selecting a conversation opens a dedicated conversation view with a clearly labeled Back to conversations control. Do not place the active conversation beneath the list. On wide screens use a conversation list beside the active thread. Keep the composer visible above navigation and the on-screen keyboard, scroll messages within the thread, and retain unsent input during polling. The active conversation must survive refresh and browser back/forward through a stable deep link. Update unread and read states after opening a thread. Never silently select a different conversation when a requested thread is missing or unauthorized.

### Message chronology and empty states

Group messages with visible calendar-date separators, including the year, using the viewer's local timezone. Each message must expose its full sent timestamp, sender, and existing delivery/read status so historical messages cannot be mistaken for current messages. Preserve chronological ordering, stable deep links, scroll behavior, and unsent text during polling and navigation between conversations. A genuinely empty conversation list must explain how to start a conversation and provide a visible New conversation action. A search with no matches must explain the filter and provide Clear search without implying that no conversations exist. An empty thread must invite the first message using the composer.

## 14. Clinical Notifications

Implement an in-app notification center.

Examples:

- New medication task
- Medication overdue
- New laboratory collection order
- New secure message
- Patient assignment changed
- New clinical documentation requirement
- Critical simulated safety alert

Notification properties:

- Type
- Recipient
- Priority
- Timestamp
- Read/unread status
- Associated patient, when applicable
- Destination route

Support:

- Mark as read
- Mark all as read
- Open related workflow
- Unread badge

Avoid generating duplicate notifications for the same event.

### Notification destinations

Message notification Open actions must resolve to the actual conversation that generated the message, including after refresh and across accounts. Preserve authorization checks. Legacy notifications must resolve their conversation from a verifiable message identifier where possible; never guess a first conversation when the source is unavailable. Marking notifications read and reading messages remain separately persisted states.

### Notification counts and conversation context

Keep the notification bell visible at all times. Hide its numeric badge when the unread notification count is zero, including initial rendering and after Mark all as read; show positive counts with an accessible unread-count label. In the authenticated notification center, message notifications must identify their source conversation and open that exact conversation. Resolve both current routes and legacy source-message identifiers. Recheck conversation membership and patient access before exposing its title or destination. If access or the source is unavailable, show a neutral unavailable state rather than leaking a title or guessing another conversation. Do not include message bodies in external notification previews. Reading messages and marking notifications read remain separate actions.

## 15. Clinical Notes and Image Capture

Implement basic nursing documentation.

### Nursing notes

Include:

- Patient
- Encounter
- Author
- Note type
- Content
- Timestamp
- Draft or signed status

Support:

- Create note
- Save draft
- Review note
- Sign note
- View note history
- Authorized addendum

Signed notes must not be silently overwritten.

### Image capture

Allow users to:

- Upload synthetic clinical images
- Capture an image using a supported device
- Associate it with a patient encounter
- Add descriptions
- View image history

For public demos, use only safe synthetic or example images.

Apply file type validation, file size limits, authorization, and safe storage practices.

## 16. Lines, Drains, and Airways

Implement an LDA documentation module.

Examples:

- Peripheral IV
- Central venous catheter
- Urinary catheter
- Surgical drain
- Oxygen device
- Airway device

Track:

- Type
- Location
- Placement date/time
- Status
- Assessment
- Maintenance activity
- Removal date/time

Support:

- Add LDA
- Document assessment
- Update status
- Remove LDA
- View history

Record every clinically relevant change.

### Separate device assessment and removal

Provide distinct Assess device and Remove device controls for each active device. Show device type, location, patient, and placement context in both forms. Assess device updates assessment/maintenance history only and cannot change status or removal timestamp. Remove device requires removal documentation and an explicit unchecked confirmation before an irreversible transition to Removed. Enforce the distinction server-side; do not interpret arbitrary truthy values as removal authorization. Record actor, time, assessment, and status changes in append-only history. Preserve previously removed devices and historical audit evidence; do not infer or repair past removal intent without evidence.

## 17. Blood Product Administration

Create an optional but functional simulated blood administration workflow.

Include:

- Blood product order
- Product identifier
- Patient verification
- Product verification
- Compatibility status from synthetic data
- Required second-user verification when configured
- Administration start
- Vital sign documentation
- Administration completion
- Reaction reporting simulation

Never represent the application as capable of independently determining clinical compatibility.

Do not allow barcode scanning alone to substitute for required authorization or second-user verification.

Use explicit states and maintain an audit trail.

All blood products and patient information must be synthetic.

## 18. Nursing Handoff

Implement shift handoff functionality.

### Handoff information

Include:

- Patient identity
- Room
- Diagnosis
- Clinical summary
- Allergies
- Code status
- Current clinical concerns
- Pending medication tasks
- Pending laboratory tasks
- Active lines and drains
- Outstanding assessments
- Follow-up actions

### Handoff workflow

1. Outgoing nurse reviews assigned patients.
2. Nurse prepares handoff information.
3. Nurse submits handoff.
4. Incoming nurse reviews handoff.
5. Incoming nurse acknowledges receipt.
6. System records acknowledgment.
7. Patient assignment can be transferred by authorized workflow.

Use structured SBAR-style fields:

- Situation
- Background
- Assessment
- Recommendation

The handoff must retain the original author and timestamp.

## 19. Patient Transport and Environmental Services

Create supporting simulated operational workflows.

These are lower-priority modules.

### Transport

Include:

- Transport request
- Origin
- Destination
- Priority
- Assigned staff
- Request status
- Pickup time
- Completion time

States:

- Requested
- Assigned
- In Progress
- Completed
- Cancelled

### Environmental services

Include:

- Room cleaning request
- Room identifier
- Priority
- Assigned staff
- Cleaning status
- Completion timestamp

These modules may use separate role-specific worklists.

Do not compromise the core nursing application to implement these secondary features.

## 20. Database Design

Design a relational schema supporting the complete clinical simulation.

Suggested entities:

### Identity and organization

- User
- Role
- ClinicalUnit
- StaffAssignment
- Shift
- PatientAssignment

### Patient records

- Patient
- Encounter
- Diagnosis
- Allergy
- ClinicalProblem
- CareTeamMember

### Medication

- MedicationCatalog
- MedicationOrder
- MedicationSchedule
- MedicationAdministration
- MedicationBarcode
- MedicationVerificationEvent

### Nursing

- NursingTask
- TaskHistory
- VitalObservation
- FlowsheetEntry
- PainAssessment
- IntakeOutputEntry
- NursingNote
- HandoffRecord
- LineDrainAirway

### Laboratory

- LaboratoryOrder
- Specimen
- SpecimenCollectionEvent
- SpecimenBarcode
- LaboratoryResult

### Communication

- Conversation
- ConversationParticipant
- Message
- Notification

### Other

- ClinicalImage
- BloodProductOrder
- BloodAdministration
- TransportRequest
- CleaningRequest
- AuditEvent

You may refine the schema based on engineering judgment.

### Database requirements

Use:

- Foreign keys
- Unique constraints
- Appropriate indexes
- Explicit status values
- UTC timestamps with local presentation
- Transactional writes
- Referential integrity
- Database migrations

Prevent duplicate medication administrations and duplicate specimen collection records through appropriate business logic and database constraints where possible.

Avoid relying solely on client-side validation.

## 21. Synthetic Clinical Dataset

Generate a rich and realistic synthetic demonstration dataset.

Minimum recommended dataset:

- 40 synthetic patients
- 3 hospital units
- 12 nurses
- 4 nursing assistants
- 3 physicians
- 2 phlebotomists
- 2 charge nurses
- 200 medication orders
- 300 medication administration events
- 200 vital sign observations
- 100 nursing tasks
- 80 laboratory orders
- 40 specimen collection scenarios
- 50 secure messages
- 30 clinical notes
- 20 handoff scenarios

These are target data volumes, not a reason to invent clinically incoherent patient histories.

### Clinical scenarios

Include at least:

1. Pneumonia
2. Diabetes management
3. Postoperative recovery
4. Heart failure
5. Chronic kidney disease
6. Urinary tract infection
7. COPD exacerbation
8. Orthopedic injury
9. Sepsis evaluation
10. General medical admission

Ensure related data is logically consistent.

Example:

A patient with pneumonia may have:

- Respiratory symptoms
- Relevant observations
- A matching diagnosis
- Laboratory orders
- Medication orders
- Nursing assessments
- Task history

### Mandatory edge-case scenarios

Create seeded patients with:

- Medication allergy conflict
- Wrong-patient barcode
- Wrong-medication barcode
- Already administered medication
- Discontinued medication order
- Overdue medication task
- Missing required assessment
- Specimen label mismatch
- Duplicate collection attempt
- Unauthorized medication administration attempt
- Unacknowledged handoff
- Abnormal vital sign warning
- PRN reassessment requirement

Expose these scenarios through documented demo patient identifiers so automated tests can find them reliably.

## 22. Cross-Module State Synchronization

This is a critical requirement.

All modules must operate on a coherent shared database.

Examples:

### Medication workflow

When a nurse administers a scheduled medication:

- Create MedicationAdministration
- Update medication schedule state
- Update MAR display
- Complete corresponding Brain task
- Update clinical timeline
- Create audit event

### Vital sign workflow

When a nurse records blood pressure:

- Save the observation
- Update latest patient summary
- Update flowsheet
- Update trend history
- Complete appropriate task
- Create audit event

### Specimen workflow

When a specimen is collected:

- Update specimen state
- Update laboratory worklist
- Complete nursing task
- Update clinical timeline
- Create audit event

### Patient assignment workflow

When a charge nurse reassigns a patient:

- Update assignment
- Update authorized patient lists
- Update nursing Brain visibility
- Record assignment history
- Generate relevant notifications

### Handoff workflow

When the incoming nurse acknowledges a handoff:

- Update handoff state
- Record acknowledgment details
- Update related workflow indicators
- Create audit event

All changes must survive page refresh, logout, and login.

## 23. Validation and Clinical Safety Simulation

Create an explicit clinical validation layer.

Requirements:

- No administration to the wrong patient
- No normal completion with wrong medication barcode
- No administration against cancelled orders
- No duplicate administration for the same scheduled occurrence
- No unauthorized medication administration
- No unauthorized access to another user's protected patient data
- No untracked modifications to signed notes
- No specimen collection completion without required identity verification
- No silent suppression of clinical validation failures

Error messages should explain what failed without exposing unnecessary sensitive information.

The application must distinguish between:

- Validation failure
- Authorization failure
- Business-rule conflict
- Missing data
- Network or server failure
- Successful completion

## 24. Audit Trail

Implement append-only audit events for important actions.

Capture:

- Actor
- Role
- Action
- Target type
- Target ID
- Timestamp
- Outcome
- Relevant change metadata
- Correlation/request identifier when useful

Examples:

- Patient chart opened
- Patient assignment changed
- Medication verification failed
- Medication administered
- Medication held
- Vital sign recorded
- Specimen collected
- Clinical note signed
- Handoff acknowledged
- Access denied

The audit log should be searchable by administrators.

Do not display passwords, session tokens, or secrets in audit records.

## 25. Demo Mode and Reset

The application must support a publicly accessible portfolio demonstration.

### Demo mode

Include a visible notice:

"Educational demonstration — synthetic patient data only. Not for clinical use."

### Reset functionality

Implement a safe synthetic demo reset mechanism.

Requirements:

- Reset only designated demo data
- Require administrator authorization
- Require explicit confirmation
- Restore deterministic seed data
- Avoid deleting schema migrations
- Never target production clinical data
- Document exactly which records are affected

For a public multi-user demo, consider isolated demo sessions or periodic restoration to prevent visitors from disrupting one another.

Do not automatically reset data after every page navigation.

### Demo guide

Create a page explaining:

- Available roles
- Important workflows
- Example test patients
- Barcode demonstration
- Medication safety scenarios
- How to restore demo data

## 26. UI Quality Requirements

Ensure every major page has:

- Functional navigation
- Proper loading states
- Empty states
- Validation messages
- Clear success confirmation
- Form cancellation
- Error recovery
- Responsive layout
- Accessible labels
- Keyboard operability where appropriate

### Important usability rules

- Patient identity should remain visible during important clinical workflows.
- High-risk actions require confirmation.
- Critical warnings cannot be dismissed accidentally.
- Avoid ambiguous unlabeled icons.
- Use generous touch targets.
- Avoid excessive scrolling in medication administration.
- Keep common tasks efficient.
- Preserve unsaved work appropriately.
- Provide clear indications of whether a record was saved.

Browser back/forward navigation must not leave the application in an inconsistent state.

Refresh must not be required to see navigation changes.

## 27. Application Security

Implement:

- CSRF protection
- Secure session handling
- Role-based authorization
- Object-level access checks
- Input validation
- Output escaping
- File upload validation
- Safe error handling
- Environment-based secrets
- Secure deployment settings

Avoid:

- Hardcoded production credentials
- Exposed debug pages
- Real patient data
- Public database dumps containing private information
- Unrestricted administrative endpoints

Public demo credentials may be documented only for dedicated synthetic demo accounts.

## 28. Testing Requirements

Implement comprehensive automated testing.

### Backend tests

Test:

- Authentication
- Permissions
- Database models
- Business rules
- Medication safety logic
- Specimen verification
- Clinical documentation
- Task state transitions
- Notifications
- Audit logging
- Demo reset

### Integration tests

Verify cross-module consistency.

Examples:

1. Medication administration updates MAR and Brain.
2. Vital sign entry updates patient summary.
3. Specimen collection updates laboratory workflow.
4. Patient reassignment updates visibility.
5. Handoff acknowledgment updates its status.
6. Signed notes retain historical integrity.

### Browser tests

Use Playwright for:

- Login
- Patient selection
- Patient chart navigation
- Medication administration
- Wrong barcode handling
- Vital sign entry
- Specimen collection
- Secure messaging
- Handoff
- Logout
- Responsive navigation

### Critical negative tests

Include tests demonstrating that:

- Nursing assistants cannot administer medications.
- Unassigned patients cannot be accessed when policy forbids it.
- Wrong-patient scans cannot complete administration.
- Wrong-medication scans cannot complete administration.
- Cancelled orders cannot be administered.
- Duplicate submissions do not create duplicate administration records.
- Browser refresh does not lose completed work.
- Unauthorized users cannot reset demo data.

### Testing reports

Provide:

- Test counts
- Passed tests
- Failed tests
- Skipped tests
- Test duration
- Failure diagnostics
- Relevant screenshots
- Reproducible commands

Do not describe tests as passed unless they have actually executed successfully.

### Iteration regression coverage

Include browser and backend regression tests for observation correction persistence and ordering; device assessment without removal, cancellation, explicit removal, and history; typed patient filtering; task title and reasons; all supported viewport widths and Mobile Preview identity; conversation selection, composer visibility, drafts during polling, deep links, and notification targeting; demo clinician discovery; and assignment access revocation/restoration. Preserve existing medication, specimen, notes, handoff, blood, image, operations, authorization, and audit tests. Run tests against an isolated database rather than the interactive demonstration database. Report executed versus untested cases accurately and preserve prior version test reports.

### Presentation and availability regression coverage

Add automated coverage for zero/positive/cleared notification badges, current and legacy notification conversation labels, revoked authorization, dated multi-day messages, actionable empty chat and unmatched search states, event attribution for inactive staff, observation detail disclosure and dated effective trends, inactive and expired medication exclusion from open views and pending counts, preserved disposition history, and server rejection of unavailable workflow mutations. Exercise desktop and narrow-screen layouts in Chromium while preserving all earlier tests and evidence. Archive V3 test results and screenshots separately. Back up and compare existing clinical data before and after upgrade; no demo reset or reseeding is permitted as an upgrade step.

## 29. Computer Use Agent Compatibility

The application will eventually be evaluated using a computer-use AI agent.

Design the interface so an AI agent can interact through visible UI actions.

Requirements:

- Meaningful button labels
- Consistent navigation
- Predictable modal behavior
- Visible confirmations
- Clear validation errors
- Stable test fixtures
- Deterministic demo scenarios
- No hidden shortcuts required for task completion

The agent must be able to:

1. Log in.
2. Identify a patient.
3. Navigate the chart.
4. Locate a clinical task.
5. Perform the permitted workflow.
6. Observe confirmation.
7. Verify the updated state.

Do not create agent-specific backdoors that bypass UI workflows.

Prepare the architecture for future CUA testing, but do not invent final benchmark results.

## 30. Development Phases

Implement incrementally.

### Phase 0: Project Foundation

- Repository setup
- Django application
- Database configuration
- Authentication foundation
- Responsive layout
- Synthetic data architecture
- Basic health endpoint

### Phase 1: Mobile EHR Foundation

- Login
- Roles
- Patient list
- Patient search
- Patient summary
- Patient assignments

### Phase 2: Nursing Brain

- Tasks
- Timeline
- Task filters
- Task state changes
- Overdue indicators

### Phase 3: MAR

- Medication orders
- Administration schedule
- MAR interface
- Medication administration records
- Medication status transitions

### Phase 4: Barcode Verification

- Patient barcodes
- Medication barcodes
- Interactive scan simulation
- Validation rules
- Safety failure scenarios

### Phase 5: Clinical Documentation

- Vital signs
- Flowsheets
- Pain assessments
- Intake/output
- Clinical trends

### Phase 6: Laboratory Collection

- Lab orders
- Specimen collection
- Barcode labels
- Specimen state transitions

### Phase 7: Communications

- Secure Chat
- Notifications
- Patient-context conversations

### Phase 8: Advanced Nursing Workflows

- Nursing notes
- LDA
- Images
- Handoff
- Patient education
- Blood administration simulation

### Phase 9: Supporting Workflows

- Transport
- Environmental services
- Administrative dashboards

### Phase 10: Integration and Quality

- Shared-state validation
- Permissions
- Audit logging
- Responsive QA
- Data reset
- Full test suite
- Documentation

Every phase must leave the application in a runnable state.

Do not postpone database architecture or authorization until the final phase.

## 31. GitHub Workflow

Use a professional development workflow.

Suggested repository:

`KateK77/careflow-rover`

Include:

- README.md
- requirements.txt
- .gitignore
- .env.example
- docs/architecture.md
- docs/reference-analysis.md
- docs/database-schema.md
- docs/workflows.md
- docs/testing.md
- docs/deployment.md
- tests/
- application source

### Version control

Commit completed milestones with meaningful messages.

Use descriptive branches for substantial work.

Do not force-push or overwrite unrelated existing work.

If remote access is available, push completed and validated work.

Avoid committing:

- Real passwords
- API keys
- Private patient information
- Local secrets
- Temporary database files
- Unnecessary generated artifacts

## 32. Documentation

Create a comprehensive README.

Include:

1. Project overview
2. Motivation
3. Technology stack
4. Features
5. Architecture
6. Installation
7. Running locally
8. Database migrations
9. Synthetic data seeding
10. Demo accounts
11. Application screenshots
12. Clinical workflow examples
13. Testing commands
14. Deployment instructions
15. Known limitations
16. Disclaimer

### Portfolio presentation

Emphasize:

- Full-stack engineering
- Healthcare software architecture
- Transactional clinical workflows
- Barcode verification simulation
- Role-based access control
- Auditability
- Integration testing
- CUA evaluation readiness

## 33. Deployment Readiness

Prepare the application for long-term portfolio demonstration.

Requirements:

- PostgreSQL-compatible settings
- Environment-based configuration
- Static asset handling
- Production-safe Django settings
- Database migration documentation
- Health check endpoint
- Demo reset strategy
- Clear hosting requirements

Prefer low-cost or free-tier-compatible infrastructure.

Do not assume free hosting is permanently available.

Document storage, uptime, sleep behavior, and database persistence limitations of the chosen provider.

Do not deploy automatically without appropriate access and authorization.

## 34. Definition of Done

The project is complete only when:

- The application starts successfully.
- Demo accounts can log in.
- Patient lists display realistic synthetic data.
- Patient charts contain coherent records.
- Nursing tasks can be completed.
- Medication administration works.
- Incorrect barcodes trigger real validation failures.
- MAR updates persist.
- Flowsheet documentation persists.
- Specimen collection works.
- Secure messages persist.
- Nursing handoff works.
- Role restrictions are enforced.
- Clinical actions generate audit records.
- Navigation works without manual page refresh.
- Mobile layouts remain usable.
- All core workflows have automated tests.
- The full test suite has been executed.
- The README contains reproducible instructions.
- The demo reset is safely scoped.
- The repository is ready for public portfolio evaluation.

A page that merely displays a workflow without implementing it does not count as complete.

## 35. Final Deliverables

Provide:

1. Working application
2. Complete source code
3. Database migrations
4. Synthetic dataset
5. Demo accounts
6. Local setup instructions
7. Functional screenshots
8. Test suite
9. Test execution report
10. Architecture documentation
11. Deployment configuration
12. GitHub repository link, if successfully published

### Final report format

Report:

- Implemented modules
- Functional workflows
- Database tables
- User roles
- Automated test results
- Known limitations
- Outstanding work
- Commit hash
- Repository URL
- Local startup command

Clearly distinguish implemented features from planned or partially implemented features.

## 36. Execution Instructions

Begin by inspecting the current workspace.

If the directory is empty, initialize a new project.

If files already exist, preserve them and determine how to proceed safely.

Then:

1. Research and document public references.
2. Define architecture and database schema.
3. Create the project foundation.
4. Implement modules in dependency order.
5. Build coherent synthetic patient scenarios.
6. Run automated tests throughout development.
7. Fix errors discovered during implementation.
8. Verify mobile and desktop layouts.
9. Prepare the GitHub repository.
10. Provide a factual final completion report.

Make reasonable engineering decisions independently.

Do not stop for routine implementation questions when the requirements already provide enough direction.

Do not claim that unfinished functionality is complete.

Prioritize functional depth, clinical workflow consistency, realistic interaction, and dependable state management.

The expected result is a substantial, portfolio-quality mobile clinical EHR simulation, not a superficial Epic-themed website.