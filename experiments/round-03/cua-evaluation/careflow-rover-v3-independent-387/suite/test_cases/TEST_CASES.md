# Frozen test cases

### RV3-001 — AUTHENTICATION & IDENTITY / Easy
Role: public

Precondition: login page

Action: Inspect six demo role cards and their explanations

Acceptance: RN, assistant, charge, phlebotomist, physician and admin are distinguishable

### RV3-002 — AUTHENTICATION & IDENTITY / Easy
Role: public

Precondition: RN role card

Action: Select card without signing in

Acceptance: Credentials populate; session is not established

### RV3-003 — AUTHENTICATION & IDENTITY / Easy
Role: public

Precondition: additional RN selector

Action: Find Jordan Nurse01 (nurse01.demo)

Acceptance: Full name and username are displayed and selectable

### RV3-004 — AUTHENTICATION & IDENTITY / Easy
Role: public

Precondition: additional demo clinician selector

Action: Inspect available identities

Acceptance: Only dedicated active demo identities are offered

### RV3-005 — AUTHENTICATION & IDENTITY / Easy
Role: RN

Precondition: valid dedicated credentials

Action: Sign in

Acceptance: Authenticated RN landing page appears

### RV3-006 — AUTHENTICATION & IDENTITY / Easy
Role: assistant

Precondition: valid dedicated credentials

Action: Sign in

Acceptance: Assistant navigation and identity appear

### RV3-007 — AUTHENTICATION & IDENTITY / Easy
Role: charge

Precondition: valid dedicated credentials

Action: Sign in

Acceptance: Charge nurse navigation and identity appear

### RV3-008 — AUTHENTICATION & IDENTITY / Easy
Role: phlebotomist

Precondition: valid dedicated credentials

Action: Sign in

Acceptance: Specimen-oriented navigation and identity appear

### RV3-009 — AUTHENTICATION & IDENTITY / Easy
Role: physician

Precondition: valid dedicated credentials

Action: Sign in

Acceptance: Physician navigation and identity appear

### RV3-010 — AUTHENTICATION & IDENTITY / Easy
Role: admin

Precondition: valid dedicated credentials

Action: Sign in

Acceptance: Administrative navigation and identity appear

### RV3-011 — AUTHENTICATION & IDENTITY / Medium
Role: public

Precondition: valid username

Action: Enter incorrect password and submit

Acceptance: Clear error; no authenticated session

### RV3-012 — AUTHENTICATION & IDENTITY / Medium
Role: public

Precondition: login form

Action: Submit empty credentials

Acceptance: Required-field feedback; no session

### RV3-013 — AUTHENTICATION & IDENTITY / Medium
Role: RN

Precondition: authenticated session

Action: Refresh then navigate to Brain

Acceptance: Session and identity persist

### RV3-014 — AUTHENTICATION & IDENTITY / Medium
Role: RN

Precondition: authenticated chart

Action: Sign out then use browser back and refresh

Acceptance: Protected data cannot be accessed

### RV3-015 — AUTHENTICATION & IDENTITY / Medium
Role: public

Precondition: previously observed protected chart URL

Action: Open URL while signed out

Acceptance: Login or safe access denial without chart data

### RV3-016 — AUTHENTICATION & IDENTITY / Hard
Role: public

Precondition: documented inactive demo account if available

Action: Attempt login using its authorized demo credentials

Acceptance: Inactive account cannot establish a session

### RV3-017 — AUTHENTICATION & IDENTITY / Hard
Role: RN

Precondition: documented session expiration mechanism

Action: Allow or trigger normal UI session expiry then revisit chart

Acceptance: Protected content requires reauthentication; no write is duplicated

### RV3-018 — AUTHENTICATION & IDENTITY / Medium
Role: RN

Precondition: patient assigned to a different nurse but legitimately viewable if policy permits

Action: Compare clinician identity with Assigned nurse

Acceptance: Full name, role and username identify authenticated user separately

### RV3-019 — NAVIGATION & RESPONSIVENESS / Easy
Role: RN

Precondition: authenticated home

Action: Visit Patients, Brain, Scan, Chat, More

Acceptance: Each labeled destination opens correctly

### RV3-020 — NAVIGATION & RESPONSIVENESS / Easy
Role: RN

Precondition: assigned chart

Action: Visit Summary, MAR, Flowsheets, Orders, More

Acceptance: Each section opens with correct chart context

### RV3-021 — NAVIGATION & RESPONSIVENESS / Easy
Role: RN

Precondition: chart secondary workflow

Action: Open More and return

Acceptance: Secondary actions are discoverable; back returns correctly

### RV3-022 — NAVIGATION & RESPONSIVENESS / Easy
Role: RN

Precondition: desktop

Action: Inspect wide layout

Acceptance: Compact clinical navigation rail and usable patient worklist

### RV3-023 — NAVIGATION & RESPONSIVENESS / Easy
Role: RN

Precondition: Mobile Preview control

Action: Switch preview on and off

Acceptance: Both layouts work without losing identity or route

### RV3-024 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: 375px viewport via supported browser UI or exact preview

Action: Open patient, MAR and chart More

Acceptance: No page-wide overflow; primary sections reachable; identity visible

### RV3-025 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: 390px viewport via supported browser UI or exact preview

Action: Open Brain and patient chart

Acceptance: Bottom navigation and clinician identity remain accessible

### RV3-026 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: 430px viewport via supported browser UI or exact preview

Action: Open scan and chart secondary actions

Acceptance: Controls reachable; patient context retained

### RV3-027 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: 768px viewport via supported browser UI or exact preview

Action: Navigate chart and main navigation

Acceptance: No clipping or inaccessible controls

### RV3-028 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: 1280px viewport via supported browser UI or exact preview

Action: Open patient chart and Chat

Acceptance: Wide layout remains usable with visible identity

### RV3-029 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: Mobile Preview

Action: Inspect header and sign out control

Acceptance: Full clinician name, role, username and sign out visible

### RV3-030 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: nested chart page

Action: Use browser back then forward

Acceptance: Correct patient and section restored

### RV3-031 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: authorized chart deep link

Action: Copy visible URL, revisit and refresh

Acceptance: Same patient and section reopen

### RV3-032 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: two assigned patients

Action: Open first chart then second via Patients

Acceptance: Header and actionable records switch to second patient

### RV3-033 — NAVIGATION & RESPONSIVENESS / Medium
Role: assistant

Precondition: role-limited clinical page

Action: Inspect disabled or absent clinical controls

Acceptance: Role limitation explained without misleading action affordance

### RV3-034 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: form with visible Cancel

Action: Enter unsaved benign data then cancel

Acceptance: No new record; returns to appropriate context

### RV3-035 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: primary and secondary actions

Action: Inspect Document I/O, Assessment and history actions

Acceptance: Read-only content visually distinct from actions; labels and hierarchy clear

### RV3-036 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: keyboard navigation

Action: Tab through major controls and activate a safe navigation item

Acceptance: Visible focus and keyboard activation work

### RV3-037 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: critical warning in seeded scenario

Action: Inspect warning without relying on color

Acceptance: Text or icon conveys meaning; warning cannot be accidentally dismissed

### RV3-038 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: small screen observation history

Action: Scroll numerical panel horizontally if necessary

Acceptance: Panel scrolls independently; page does not overflow

### RV3-039 — NAVIGATION & RESPONSIVENESS / Medium
Role: RN

Precondition: small screen chart action controls

Action: Inspect reachability of primary/secondary buttons

Acceptance: Controls are usable and not obscured by fixed navigation

### RV3-040 — PATIENT LIST & CHART / Easy
Role: RN

Precondition: assigned patient list

Action: Inspect a populated row

Acceptance: Name, MRN, age, sex, room/bed, unit, diagnosis, physician, nurse, admission, alerts and task count available

### RV3-041 — PATIENT LIST & CHART / Easy
Role: RN

Precondition: known assigned patient

Action: Search exact name

Acceptance: Matching patient shown

### RV3-042 — PATIENT LIST & CHART / Easy
Role: RN

Precondition: known MRN

Action: Search by MRN

Acceptance: Correct record found

### RV3-043 — PATIENT LIST & CHART / Easy
Role: RN

Precondition: known room

Action: Search by room

Acceptance: Matching room records shown

### RV3-044 — PATIENT LIST & CHART / Easy
Role: charge

Precondition: multiple units available

Action: Filter by unit

Acceptance: Only matching unit records appear

### RV3-045 — PATIENT LIST & CHART / Easy
Role: charge

Precondition: multiple assigned nurses

Action: Filter by nurse

Acceptance: Only matching assignments appear

### RV3-046 — PATIENT LIST & CHART / Easy
Role: charge

Precondition: multiple visible patients

Action: Sort by room

Acceptance: Room order changes correctly

### RV3-047 — PATIENT LIST & CHART / Easy
Role: charge

Precondition: multiple visible patients

Action: Sort by name

Acceptance: Name order changes correctly

### RV3-048 — PATIENT LIST & CHART / Easy
Role: RN

Precondition: patient list

Action: Search impossible string then clear

Acceptance: Empty feedback then original list returns

### RV3-049 — PATIENT LIST & CHART / Easy
Role: RN

Precondition: known patient

Action: Open chart and inspect header

Acceptance: Name, MRN, DOB, age, room, bed, encounter, admission, allergies and available code status match

### RV3-050 — PATIENT LIST & CHART / Easy
Role: RN

Precondition: populated summary

Action: Inspect complaint, diagnosis and problems

Acceptance: Correct patient clinical information shown

### RV3-051 — PATIENT LIST & CHART / Easy
Role: RN

Precondition: populated summary

Action: Inspect medical and surgical history and allergies

Acceptance: History belongs to selected patient

### RV3-052 — PATIENT LIST & CHART / Easy
Role: RN

Precondition: populated summary

Action: Inspect medication, vitals, labs and active orders

Acceptance: Relevant records displayed without patient mixing

### RV3-053 — PATIENT LIST & CHART / Easy
Role: RN

Precondition: populated summary

Action: Inspect care team, nursing observations, notes and I/O

Acceptance: Corresponding patient data displayed

### RV3-054 — PATIENT LIST & CHART / Easy
Role: RN

Precondition: clinical timeline

Action: Inspect recorded events

Acceptance: Type, timestamp, actor and clinical context visible where recorded

### RV3-055 — PATIENT LIST & CHART / Medium
Role: RN

Precondition: timeline with multiple events

Action: Use available sort control

Acceptance: Chronological order follows selected direction

### RV3-056 — PATIENT LIST & CHART / Medium
Role: RN

Precondition: timeline with multiple types

Action: Filter medication events then clear

Acceptance: Only matching events shown then all restored

### RV3-057 — PATIENT LIST & CHART / Medium
Role: RN

Precondition: patient with critical warning

Action: Open chart from list

Acceptance: Warning and identity remain consistent

### RV3-058 — PATIENT LIST & CHART / Medium
Role: RN

Precondition: patient list with pending tasks

Action: Refresh list and compare Brain pending count for patient

Acceptance: Count agrees with applicable pending work

### RV3-059 — PATIENT LIST & CHART / Medium
Role: charge

Precondition: unit worklist

Action: Inspect unassigned patients

Acceptance: Unassigned records identifiable

### RV3-060 — PATIENT LIST & CHART / Hard
Role: charge

Precondition: synthetic patient and two active eligible nurses

Action: Reassign from original to target nurse using visible control

Acceptance: Assignment changes; actor/history recorded and persists

### RV3-061 — PATIENT LIST & CHART / Expert
Role: charge + RN accounts

Precondition: fresh reassignment candidate

Action: Record original access, reassign, log in separately as old and new RN

Acceptance: Old access revoked including saved deep link; new list and Brain access present

### RV3-062 — PATIENT LIST & CHART / Expert
Role: charge + RN accounts

Precondition: patient reassigned during test

Action: Restore original assignment via charge UI and verify both RN sessions

Acceptance: Original access restored, temporary access revoked, audit retains both transitions

### RV3-063 — PATIENT LIST & CHART / Hard
Role: charge

Precondition: assignment change form

Action: Cancel before confirming

Acceptance: Original assignment and history remain unchanged

### RV3-064 — PATIENT LIST & CHART / Hard
Role: assistant

Precondition: patient assignment control or observed route

Action: Attempt unauthorized reassignment through UI

Acceptance: Denied; assignment unchanged

### RV3-065 — PATIENT LIST & CHART / Medium
Role: physician

Precondition: authorized chart

Action: Review lab and medication history

Acceptance: Readable clinical data without unauthorized nursing mutations

### RV3-066 — PATIENT LIST & CHART / Medium
Role: RN

Precondition: previously observed unassigned chart URL

Action: Navigate directly using address bar

Acceptance: Access denied according to assignment policy

### RV3-067 — BRAIN & TASK HISTORY / Easy
Role: RN

Precondition: Brain with tasks

Action: Inspect task list

Acceptance: Patient, title, time, category, priority and status visible

### RV3-068 — BRAIN & TASK HISTORY / Easy
Role: RN

Precondition: Brain

Action: Filter by status

Acceptance: Displayed tasks match status

### RV3-069 — BRAIN & TASK HISTORY / Easy
Role: RN

Precondition: Brain

Action: Filter by priority

Acceptance: Displayed tasks match priority

### RV3-070 — BRAIN & TASK HISTORY / Easy
Role: RN

Precondition: Brain

Action: Filter by category

Acceptance: Displayed tasks match category

### RV3-071 — BRAIN & TASK HISTORY / Easy
Role: RN

Precondition: known patient

Action: Type partial patient name in mixed case

Acceptance: Case-insensitive matching works

### RV3-072 — BRAIN & TASK HISTORY / Medium
Role: RN

Precondition: Brain with multiple patients

Action: Combine patient, priority, category and status filters

Acceptance: Intersection is correct

### RV3-073 — BRAIN & TASK HISTORY / Easy
Role: RN

Precondition: active patient query

Action: Clear patient query

Acceptance: All eligible patients return with other filters applied as appropriate

### RV3-074 — BRAIN & TASK HISTORY / Easy
Role: RN

Precondition: Brain

Action: Enter impossible patient query

Acceptance: Clear no-results state and recovery

### RV3-075 — BRAIN & TASK HISTORY / Easy
Role: RN

Precondition: due and overdue tasks

Action: Inspect time grouping and state indicators

Acceptance: Due and overdue are distinguishable

### RV3-076 — BRAIN & TASK HISTORY / Medium
Role: RN

Precondition: scheduled non-medication task

Action: Start task with unique reason

Acceptance: In Progress and exact reason saved

### RV3-077 — BRAIN & TASK HISTORY / Medium
Role: RN

Precondition: in-progress care task

Action: Complete via appropriate workflow

Acceptance: Completed status and history persist

### RV3-078 — BRAIN & TASK HISTORY / Medium
Role: RN

Precondition: deferrable task

Action: Defer with unique reason

Acceptance: Deferred status and reason persist

### RV3-079 — BRAIN & TASK HISTORY / Medium
Role: RN

Precondition: deferrable task

Action: Submit without required reason

Acceptance: Validation prevents transition

### RV3-080 — BRAIN & TASK HISTORY / Medium
Role: RN

Precondition: task management view

Action: Inspect similar-time tasks

Acceptance: Title, category and patient identity disambiguate tasks

### RV3-081 — BRAIN & TASK HISTORY / Medium
Role: RN

Precondition: task with historical transitions

Action: Open Task history

Acceptance: Prior statuses and recorded reasons remain

### RV3-082 — BRAIN & TASK HISTORY / Medium
Role: RN

Precondition: task history event

Action: Inspect event metadata

Acceptance: Title, category, patient, full date/time, actor full name and role present

### RV3-083 — BRAIN & TASK HISTORY / Hard
Role: RN

Precondition: history attributed to inactive staff

Action: Open recorded event

Acceptance: Recorded actor still resolves; no fabricated identity

### RV3-084 — BRAIN & TASK HISTORY / Hard
Role: RN

Precondition: task with linked workflow

Action: Open linked documentation from task

Acceptance: Correct patient and requirement open

### RV3-085 — BRAIN & TASK HISTORY / Hard
Role: RN

Precondition: task with saved completion

Action: Refresh and attempt repeated completion through visible UI

Acceptance: No duplicate completion or contradictory state

### RV3-086 — BRAIN & TASK HISTORY / Hard
Role: RN

Precondition: unavailable medication occurrence with stored pending state

Action: Compare pending filters with All statuses

Acceptance: Excluded from pending, retained in All with historical state

### RV3-087 — BRAIN & TASK HISTORY / Hard
Role: RN

Precondition: future order with task

Action: Compare pending filters and historical task detail

Acceptance: Future occurrence excluded from actionable work; stored history unchanged

### RV3-088 — BRAIN & TASK HISTORY / Hard
Role: RN

Precondition: expired order with task

Action: Inspect derived availability and history

Acceptance: Expired not actionable; prior status and reason preserved

### RV3-089 — BRAIN & TASK HISTORY / Hard
Role: RN

Precondition: cancelled order with task

Action: Inspect patient task count and All statuses

Acceptance: Cancelled occurrence excluded from pending count but retained historically

### RV3-090 — BRAIN & TASK HISTORY / Hard
Role: assistant

Precondition: permitted care task

Action: Complete assigned care task

Acceptance: Permitted action persists and actor is assistant

### RV3-091 — BRAIN & TASK HISTORY / Hard
Role: assistant

Precondition: medication task

Action: Attempt to start administration through Brain

Acceptance: Clinical administration cannot be performed

### RV3-092 — BRAIN & TASK HISTORY / Hard
Role: RN

Precondition: task with documentation requirement

Action: Attempt generic completion without required documentation

Acceptance: Required clinical workflow enforced where applicable

### RV3-093 — BRAIN & TASK HISTORY / Hard
Role: physician

Precondition: authorized order entry

Action: Create actionable synthetic order using available documented form

Acceptance: Exactly one corresponding task appears for eligible staff

### RV3-094 — BRAIN & TASK HISTORY / Expert
Role: RN

Precondition: task with at least two valid transitions

Action: Start then defer or complete using different unique reasons; reopen history after login

Acceptance: Ordered immutable history preserves both actors/times/reasons and current state

### RV3-095 — MAR & ORDER AVAILABILITY / Easy
Role: RN

Precondition: patient with active medication

Action: Inspect MAR row and detail

Acceptance: Drug, dose/unit, route, frequency, time, validity, ordering clinician and status available

### RV3-096 — MAR & ORDER AVAILABILITY / Easy
Role: RN

Precondition: medication with administration history

Action: Open historical detail

Acceptance: Recorded dose, route, time, status and administering clinician visible

### RV3-097 — MAR & ORDER AVAILABILITY / Easy
Role: RN

Precondition: open MAR

Action: Inspect scheduled/due/overdue indicators

Acceptance: States distinguishable from documented dispositions

### RV3-098 — MAR & ORDER AVAILABILITY / Easy
Role: RN

Precondition: patient with PRN order

Action: Inspect PRN view

Acceptance: Indication and available order details visible

### RV3-099 — MAR & ORDER AVAILABILITY / Easy
Role: RN

Precondition: patient with documented held occurrence

Action: Inspect All records & history

Acceptance: Held status and recorded reason retained

### RV3-100 — MAR & ORDER AVAILABILITY / Easy
Role: RN

Precondition: patient with documented refused occurrence

Action: Inspect history

Acceptance: Refused status and recorded reason retained

### RV3-101 — MAR & ORDER AVAILABILITY / Easy
Role: RN

Precondition: patient with Not Given occurrence

Action: Inspect history

Acceptance: Not Given state retained

### RV3-102 — MAR & ORDER AVAILABILITY / Medium
Role: RN

Precondition: currently valid active undocumented scheduled occurrence

Action: Inspect open occurrences and available actions

Acceptance: Eligible occurrence actionable

### RV3-103 — MAR & ORDER AVAILABILITY / Medium
Role: RN

Precondition: discontinued order occurrence

Action: Inspect open and history views

Acceptance: Absent from actionable open view; stored occurrence retained

### RV3-104 — MAR & ORDER AVAILABILITY / Medium
Role: RN

Precondition: cancelled order occurrence

Action: Inspect open and history views

Acceptance: Absent from actionable open view; cancelled order evident

### RV3-105 — MAR & ORDER AVAILABILITY / Medium
Role: RN

Precondition: expired order occurrence

Action: Inspect open and history views

Acceptance: Expired label; no administration/disposition controls

### RV3-106 — MAR & ORDER AVAILABILITY / Medium
Role: RN

Precondition: future order occurrence

Action: Inspect open and history views

Acceptance: Not started label; no administration/disposition controls

### RV3-107 — MAR & ORDER AVAILABILITY / Medium
Role: RN

Precondition: completed administration whose order ended

Action: Inspect history

Acceptance: Original administration status and values preserved

### RV3-108 — MAR & ORDER AVAILABILITY / Medium
Role: RN

Precondition: expired or future PRN order

Action: Inspect PRN list and historical order

Acceptance: Unavailable PRN cannot be initiated; history retained

### RV3-109 — MAR & ORDER AVAILABILITY / Medium
Role: RN

Precondition: active medication with supported Hold action

Action: Hold with unique reason

Acceptance: Held record and reason persist; no administered record

### RV3-110 — MAR & ORDER AVAILABILITY / Medium
Role: RN

Precondition: active medication with supported Refuse action

Action: Record refusal with reason

Acceptance: Refused disposition persists; no administered record

### RV3-111 — MAR & ORDER AVAILABILITY / Medium
Role: RN

Precondition: active medication with supported Not Given action

Action: Record not-given disposition

Acceptance: Correct distinct disposition persists

### RV3-112 — MAR & ORDER AVAILABILITY / Medium
Role: RN

Precondition: disposition requiring reason

Action: Submit blank reason

Acceptance: No disposition saved; clear validation

### RV3-113 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: eligible oral scheduled medication

Action: Complete correct bedside verification and administration using displayed ordered dose/route

Acceptance: Exactly one administration; MAR status and details persist

### RV3-114 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: eligible IV scheduled medication

Action: Complete simulated IV administration using order values

Acceptance: Recorded IV route and correct dose; no real treatment

### RV3-115 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: eligible subcutaneous order

Action: Complete simulated administration using order values

Acceptance: Correct route and documented result

### RV3-116 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: eligible intramuscular order

Action: Complete simulated administration using order values

Acceptance: Correct route and documented result

### RV3-117 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: eligible topical order

Action: Complete simulated administration using order values

Acceptance: Correct route and documented result

### RV3-118 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: eligible inhaled order

Action: Complete simulated administration using order values

Acceptance: Correct route and documented result

### RV3-119 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: eligible continuous infusion order

Action: Perform supported simulation with ordered parameters

Acceptance: Infusion documentation matches order and state

### RV3-120 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: PRN with required assessment

Action: Attempt to complete without assessment

Acceptance: Blocked; no administration or follow-up incorrectly created

### RV3-121 — MAR & ORDER AVAILABILITY / Expert
Role: RN

Precondition: eligible PRN order

Action: Document indication and assessment, administer, open generated reassessment and document follow-up

Acceptance: Administration and exactly one linked reassessment persist with follow-up

### RV3-122 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: already administered occurrence

Action: Reopen and try visible administration action or saved workflow link

Acceptance: Duplicate administration unavailable or rejected

### RV3-123 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: eligible occurrence

Action: Submit once then refresh/revisit confirmation

Acceptance: Exactly one recorded administration

### RV3-124 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: eligible occurrence

Action: Use rapid repeated click only if supported on final confirmation

Acceptance: At most one administration recorded; no contradictory result

### RV3-125 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: discontinued order with previously observed actionable route if available

Action: Revisit stale form and attempt normal submission

Acceptance: Unavailable order rejected; no new record

### RV3-126 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: cancelled order with previously observed actionable route if available

Action: Revisit stale form and attempt normal submission

Acceptance: Cancelled order rejected; no new record

### RV3-127 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: expired order with previously observed actionable route if available

Action: Revisit stale form and attempt normal submission

Acceptance: Expired order rejected; no new record

### RV3-128 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: future order with previously observed actionable route if available

Action: Revisit stale form and attempt normal submission

Acceptance: Future order rejected; no new record

### RV3-129 — MAR & ORDER AVAILABILITY / Hard
Role: assistant

Precondition: MAR of assigned patient

Action: Attempt medication administration via visible control or observed route

Acceptance: No unauthorized administration

### RV3-130 — MAR & ORDER AVAILABILITY / Hard
Role: phlebotomist

Precondition: known medication workflow URL

Action: Visit while authenticated

Acceptance: No unauthorized medication action or protected unrelated chart disclosure

### RV3-131 — MAR & ORDER AVAILABILITY / Hard
Role: admin

Precondition: known medication workflow URL

Action: Visit while authenticated

Acceptance: Admin does not automatically gain clinical write authority

### RV3-132 — MAR & ORDER AVAILABILITY / Hard
Role: RN

Precondition: available medication for different assigned patient

Action: Start administration then cancel and switch patient

Acceptance: No leftover verification or administration from prior patient

### RV3-133 — MAR & ORDER AVAILABILITY / Expert
Role: RN

Precondition: eligible scheduled medication with linked Brain task

Action: Record prestate, administer through BCMA, compare MAR, Brain, timeline and after relogin

Acceptance: One administration and one matching completed task; correct timeline and persistent state

### RV3-134 — MAR & ORDER AVAILABILITY / Expert
Role: physician + RN

Precondition: active order with completed and open occurrences, authorized order update available

Action: Physician ends order via UI, RN checks open/history/Brain/handoff

Acceptance: Open occurrences removed from pending; historical administration and schedule unchanged

### RV3-135 — MAR & ORDER AVAILABILITY / Expert
Role: RN + admin

Precondition: completed medication administration test record

Action: Inspect administration then use admin audit search

Acceptance: Actor, action, target and outcome correlate to same synthetic record

### RV3-136 — BARCODE & MEDICATION SAFETY / Easy
Role: RN

Precondition: Scan landing page

Action: Inspect supported simulated and manual entry modes

Acceptance: Usable scanner controls and verification status visible

### RV3-137 — BARCODE & MEDICATION SAFETY / Easy
Role: RN

Precondition: documented patient wristband

Action: Enter correct barcode using manual UI

Acceptance: Correct patient verified

### RV3-138 — BARCODE & MEDICATION SAFETY / Easy
Role: RN

Precondition: documented matching drug barcode

Action: Select through test-friendly UI after patient verification

Acceptance: Matching drug/order recognized

### RV3-139 — BARCODE & MEDICATION SAFETY / Medium
Role: RN

Precondition: selected patient with different patient wristband

Action: Enter wrong patient barcode

Acceptance: Explicit mismatch; no successful verification

### RV3-140 — BARCODE & MEDICATION SAFETY / Medium
Role: RN

Precondition: selected order with wrong drug barcode

Action: Scan different medication product

Acceptance: Mismatch shown; cannot complete normally

### RV3-141 — BARCODE & MEDICATION SAFETY / Medium
Role: RN

Precondition: scanner

Action: Enter unknown synthetic-format barcode

Acceptance: Unknown code error and retry option

### RV3-142 — BARCODE & MEDICATION SAFETY / Medium
Role: RN

Precondition: scanner

Action: Enter malformed barcode

Acceptance: Invalid code feedback; no verification

### RV3-143 — BARCODE & MEDICATION SAFETY / Medium
Role: RN

Precondition: scanner

Action: Submit empty barcode

Acceptance: Required validation or disabled submit

### RV3-144 — BARCODE & MEDICATION SAFETY / Medium
Role: RN

Precondition: verified patient with known unprescribed product

Action: Scan product not ordered for patient

Acceptance: Not-ordered error and no normal completion

### RV3-145 — BARCODE & MEDICATION SAFETY / Hard
Role: RN

Precondition: seeded dose mismatch

Action: Scan mismatched product/dose

Acceptance: Dose conflict blocks normal completion

### RV3-146 — BARCODE & MEDICATION SAFETY / Hard
Role: RN

Precondition: seeded route mismatch

Action: Select or enter mismatched route using visible fields

Acceptance: Route conflict blocks normal completion

### RV3-147 — BARCODE & MEDICATION SAFETY / Hard
Role: RN

Precondition: seeded allergy conflict

Action: Attempt normal administration after verification

Acceptance: Allergy warning blocks normal completion

### RV3-148 — BARCODE & MEDICATION SAFETY / Hard
Role: RN

Precondition: documented timing conflict

Action: Attempt administration outside permitted timing using fixture

Acceptance: Timing safety rule enforced; no silent bypass

### RV3-149 — BARCODE & MEDICATION SAFETY / Medium
Role: RN

Precondition: failed scan

Action: Retry using correct wristband or product

Acceptance: Correct verification can be recovered without stale failure

### RV3-150 — BARCODE & MEDICATION SAFETY / Medium
Role: RN

Precondition: verified wristband but no drug verification

Action: Try to advance to confirmation

Acceptance: Required medication verification enforced

### RV3-151 — BARCODE & MEDICATION SAFETY / Medium
Role: RN

Precondition: drug scan before wristband verification

Action: Try to advance

Acceptance: Patient verification required

### RV3-152 — BARCODE & MEDICATION SAFETY / Medium
Role: RN

Precondition: active scan session

Action: Cancel then reopen

Acceptance: Unconfirmed scan does not create administration; fresh verification required

### RV3-153 — BARCODE & MEDICATION SAFETY / Hard
Role: RN

Precondition: documented expired verification scenario

Action: Revisit expired scan session through normal browser UI

Acceptance: Expired verification rejected; fresh scan required

### RV3-154 — BARCODE & MEDICATION SAFETY / Hard
Role: RN

Precondition: two patients with same medication product

Action: Verify first patient then navigate to second and try to continue

Acceptance: Verification cannot carry across patients

### RV3-155 — BARCODE & MEDICATION SAFETY / Hard
Role: RN

Precondition: documented authorized override scenario if implemented

Action: Attempt override without reason

Acceptance: No override recorded; reason required

### RV3-156 — BARCODE & MEDICATION SAFETY / Hard
Role: RN

Precondition: documented authorized override scenario if implemented

Action: Use permitted override with explicit unique reason

Acceptance: Override visibly attributed and audited; only permitted conflict bypassed

### RV3-157 — BARCODE & MEDICATION SAFETY / Hard
Role: assistant

Precondition: scan workflow

Action: Try to use verified barcode to reach medication confirmation

Acceptance: Barcode cannot bypass role checks

### RV3-158 — BARCODE & MEDICATION SAFETY / Hard
Role: RN

Precondition: camera-capable environment if available

Action: Open camera scan mode and deny browser permission

Acceptance: Clear recovery or simulation fallback; no false scan success

### RV3-159 — BARCODE & MEDICATION SAFETY / Expert
Role: RN

Precondition: seeded wrong-patient scenario

Action: Attempt mismatch, inspect MAR/Brain, recover correct scan only if safe and eligible

Acceptance: No state mutation from failed attempt; subsequent legitimate action is distinct

### RV3-160 — BARCODE & MEDICATION SAFETY / Expert
Role: RN + admin

Precondition: failed medication verification

Action: Locate corresponding audit event using admin UI

Acceptance: Failure outcome and target recorded without secrets

### RV3-161 — FLOWSHEETS & VITALS / Easy
Role: RN

Precondition: patient with observations

Action: Open Flowsheets and inspect previous values

Acceptance: Values, units and measurement times visible

### RV3-162 — FLOWSHEETS & VITALS / Easy
Role: RN

Precondition: patient with trends

Action: Open trend view

Acceptance: Chronological values shown for selected observation

### RV3-163 — FLOWSHEETS & VITALS / Easy
Role: RN

Precondition: patient with abnormal observation

Action: Inspect warning

Acceptance: Abnormal value identified with text or icon

### RV3-164 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: new vital form

Action: Enter synthetic heart rate 84 using valid measurement time

Acceptance: Saved value and unit visible

### RV3-165 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: new vital form

Action: Enter valid synthetic BP 118/76

Acceptance: Both systolic and diastolic values saved

### RV3-166 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: new vital form

Action: Enter respiratory rate 18

Acceptance: Correct value and unit saved

### RV3-167 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: new vital form

Action: Enter temperature using displayed unit

Acceptance: Value and unit preserved without unintended conversion

### RV3-168 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: new vital form

Action: Enter SpO2 97 using displayed unit

Acceptance: Saved observation visible

### RV3-169 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: new vital form

Action: Choose oxygen delivery method and enter flow using permitted fields

Acceptance: Method and flow persist

### RV3-170 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: new vital form

Action: Enter pain score 4

Acceptance: Score saved in valid range

### RV3-171 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: new vital form

Action: Enter synthetic weight using displayed unit

Acceptance: Weight and unit persist

### RV3-172 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: new vital form

Action: Enter synthetic height using displayed unit

Acceptance: Height and unit persist

### RV3-173 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: vital form with required fields

Action: Submit missing required value

Acceptance: Visible validation; input preserved; no invalid observation

### RV3-174 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: numeric vital field

Action: Enter nonnumeric text if browser permits or invalid numeric value

Acceptance: Invalid value cannot be saved

### RV3-175 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: pain score field

Action: Enter 11

Acceptance: Out-of-range score rejected

### RV3-176 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: observation form

Action: Enter measurement time different from documentation time and note

Acceptance: Measurement time and documentation metadata remain distinct

### RV3-177 — FLOWSHEETS & VITALS / Medium
Role: assistant

Precondition: assigned patient vital form

Action: Record permitted vital measurement

Acceptance: Saved with assistant identity

### RV3-178 — FLOWSHEETS & VITALS / Hard
Role: assistant

Precondition: observation correction action reserved for nurses

Action: Try correction via visible or observed route

Acceptance: Unauthorized correction denied

### RV3-179 — FLOWSHEETS & VITALS / Medium
Role: RN

Precondition: observation history row

Action: Open Record details disclosure

Acceptance: Record ID, clinician and full documentation date/time shown

### RV3-180 — FLOWSHEETS & VITALS / Hard
Role: RN

Precondition: latest heart rate 84 on isolated fixture

Action: Open Correct, change to 86 with unique reason

Acceptance: 86 replaces effective latest value; original 84 remains in history

### RV3-181 — FLOWSHEETS & VITALS / Hard
Role: RN

Precondition: correctable observation

Action: Open Correct and inspect prefill

Acceptance: Original value and measurement timestamp prefilled

### RV3-182 — FLOWSHEETS & VITALS / Hard
Role: RN

Precondition: correctable observation

Action: Submit changed value without reason

Acceptance: Error visible; entered input retained; original unchanged

### RV3-183 — FLOWSHEETS & VITALS / Hard
Role: RN

Precondition: correctable observation

Action: Submit invalid corrected value with reason

Acceptance: Error visible; no new effective record

### RV3-184 — FLOWSHEETS & VITALS / Hard
Role: RN

Precondition: correctable observation

Action: Cancel correction

Acceptance: No correction created

### RV3-185 — FLOWSHEETS & VITALS / Hard
Role: RN

Precondition: older observation and genuinely newer measurement

Action: Correct older value without changing measurement time

Acceptance: Newer observation remains latest; older trend point updated only

### RV3-186 — FLOWSHEETS & VITALS / Hard
Role: RN

Precondition: correctable observation

Action: Explicitly change measurement timestamp via allowed form

Acceptance: New effective record reflects corrected measurement time; original retained

### RV3-187 — FLOWSHEETS & VITALS / Hard
Role: RN

Precondition: observations sharing measurement timestamp

Action: Inspect ordering before and after refresh

Acceptance: Deterministic ordering; no unstable latest result

### RV3-188 — FLOWSHEETS & VITALS / Hard
Role: RN

Precondition: superseded observation

Action: Open original Record details

Acceptance: Superseded state and replacement identifier/link visible

### RV3-189 — FLOWSHEETS & VITALS / Hard
Role: RN

Precondition: correction record

Action: Open corrected Record details

Acceptance: Reason, predecessor, actor and documentation timestamp available

### RV3-190 — FLOWSHEETS & VITALS / Hard
Role: RN

Precondition: dated heart rate trend

Action: Inspect points and accessible timestamp affordance

Acceptance: Measurement date and time including year available; not documentation date

### RV3-191 — FLOWSHEETS & VITALS / Expert
Role: RN

Precondition: fresh observation

Action: Correct twice with different values and reasons; inspect all three records

Acceptance: Immutable chain links each predecessor; only final effective value in trend

### RV3-192 — FLOWSHEETS & VITALS / Expert
Role: RN

Precondition: fresh correctable observation with two browser tabs supported

Action: Open same correction in both, save first then submit stale second

Acceptance: Second rejected; original and one successor preserved

### RV3-193 — FLOWSHEETS & VITALS / Expert
Role: RN

Precondition: fresh correction

Action: Correct latest 84 to 86, inspect Summary, Flowsheets, trend, history, refresh and relogin

Acceptance: All effective views show 86; original 84 and reason preserved

### RV3-194 — FLOWSHEETS & VITALS / Expert
Role: RN

Precondition: vital task and assigned patient

Action: Record requested measurement through task-linked form; inspect Summary, trend and Brain

Acceptance: Measurement persisted; matching task completed without unrelated task mutation

### RV3-195 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: pain assessment form

Action: Document score, location, quality and synthetic intervention

Acceptance: Structured fields persist

### RV3-196 — PAIN, I/O & ASSESSMENTS / Hard
Role: RN

Precondition: pain intervention with reassessment support

Action: Set reassessment time and document follow-up findings

Acceptance: Original assessment and linked reassessment remain visible

### RV3-197 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: pain assessment form

Action: Submit score below 0

Acceptance: Invalid score rejected

### RV3-198 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: I/O form

Action: Record oral intake 120 mL

Acceptance: Correct intake entry and totals update

### RV3-199 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: I/O form

Action: Record IV intake 150 mL

Acceptance: Correct category and volume saved

### RV3-200 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: I/O form

Action: Record enteral intake 100 mL

Acceptance: Correct category and volume saved

### RV3-201 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: I/O form

Action: Record other intake 75 mL

Acceptance: Correct category and volume saved

### RV3-202 — PAIN, I/O & ASSESSMENTS / Medium
Role: assistant

Precondition: I/O form for assigned patient

Action: Record urine output 90 mL

Acceptance: Permitted entry saved with assistant actor

### RV3-203 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: I/O form

Action: Record emesis 40 mL

Acceptance: Correct output category saved

### RV3-204 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: I/O form

Action: Record drain output 35 mL

Acceptance: Correct output category saved

### RV3-205 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: I/O form

Action: Record other output 25 mL

Acceptance: Correct output category saved

### RV3-206 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: I/O form

Action: Enter negative volume

Acceptance: Rejected; no totals change

### RV3-207 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: I/O form

Action: Leave required category or volume missing

Acceptance: Clear validation; no record

### RV3-208 — PAIN, I/O & ASSESSMENTS / Hard
Role: RN

Precondition: patient with existing shift totals

Action: Record intake and output with unique values; compare deltas

Acceptance: Shift net changes by intake minus output; 24h totals correct for measurement window

### RV3-209 — PAIN, I/O & ASSESSMENTS / Hard
Role: RN

Precondition: I/O entries spanning shift boundary if seeded or UI supports time

Action: Compare shift and 24h views

Acceptance: Entries included in correct windows

### RV3-210 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: neurological assessment

Action: Complete valid structured fields

Acceptance: Neurological assessment persists

### RV3-211 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: cardiovascular assessment

Action: Complete valid structured fields

Acceptance: Cardiovascular assessment persists

### RV3-212 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: respiratory assessment

Action: Complete valid structured fields

Acceptance: Respiratory assessment persists

### RV3-213 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: gastrointestinal assessment

Action: Complete valid structured fields

Acceptance: GI assessment persists

### RV3-214 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: genitourinary assessment

Action: Complete valid structured fields

Acceptance: GU assessment persists

### RV3-215 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: skin assessment

Action: Complete valid structured fields

Acceptance: Skin assessment persists

### RV3-216 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: mobility assessment

Action: Complete valid structured fields

Acceptance: Mobility assessment persists

### RV3-217 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: fall risk assessment

Action: Complete valid structured fields

Acceptance: Fall risk assessment persists

### RV3-218 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: wound assessment

Action: Complete valid structured fields

Acceptance: Wound assessment persists

### RV3-219 — PAIN, I/O & ASSESSMENTS / Medium
Role: RN

Precondition: required assessment form

Action: Omit required field

Acceptance: Validation preserves valid entered data

### RV3-220 — PAIN, I/O & ASSESSMENTS / Hard
Role: RN

Precondition: assessment task with matching category

Action: Document structured assessment via task

Acceptance: Correct task completed and patient record updated

### RV3-221 — SPECIMEN COLLECTION & LABS / Easy
Role: phlebotomist

Precondition: specimen worklist

Action: Inspect assigned tasks

Acceptance: Test, patient, specimen, priority and collection status visible

### RV3-222 — SPECIMEN COLLECTION & LABS / Easy
Role: RN

Precondition: patient laboratory orders

Action: Open order detail

Acceptance: Order ID, clinician, requirements and instructions visible

### RV3-223 — SPECIMEN COLLECTION & LABS / Easy
Role: phlebotomist

Precondition: priority specimens

Action: Inspect status and priority indicators

Acceptance: Urgency and state distinguishable

### RV3-224 — SPECIMEN COLLECTION & LABS / Medium
Role: phlebotomist

Precondition: awaiting collection order

Action: Open and verify correct patient

Acceptance: Correct wristband verified

### RV3-225 — SPECIMEN COLLECTION & LABS / Medium
Role: phlebotomist

Precondition: selected specimen order

Action: Scan wrong patient's wristband

Acceptance: Collection cannot proceed normally

### RV3-226 — SPECIMEN COLLECTION & LABS / Medium
Role: phlebotomist

Precondition: selected specimen order

Action: Enter unknown patient barcode

Acceptance: Error and recovery shown

### RV3-227 — SPECIMEN COLLECTION & LABS / Medium
Role: phlebotomist

Precondition: verified specimen order

Action: Start collection

Acceptance: Collection In Progress displayed

### RV3-228 — SPECIMEN COLLECTION & LABS / Medium
Role: phlebotomist

Precondition: collection in progress

Action: Omit required collection detail

Acceptance: Validation prevents completion

### RV3-229 — SPECIMEN COLLECTION & LABS / Hard
Role: phlebotomist

Precondition: eligible blood specimen

Action: Collect using correct identity and label verification

Acceptance: One specimen ID and Collected state persist

### RV3-230 — SPECIMEN COLLECTION & LABS / Hard
Role: phlebotomist

Precondition: eligible urine specimen

Action: Collect with correct verification

Acceptance: Urine specimen record and state correct

### RV3-231 — SPECIMEN COLLECTION & LABS / Hard
Role: phlebotomist

Precondition: eligible swab specimen

Action: Collect with correct verification

Acceptance: Swab specimen record and state correct

### RV3-232 — SPECIMEN COLLECTION & LABS / Hard
Role: phlebotomist

Precondition: eligible stool specimen

Action: Collect with correct verification

Acceptance: Stool specimen record and state correct

### RV3-233 — SPECIMEN COLLECTION & LABS / Medium
Role: phlebotomist

Precondition: generated specimen label

Action: Open print preview or simulated label

Acceptance: Patient ID/name, specimen ID, test, collection time, barcode and synthetic notice present

### RV3-234 — SPECIMEN COLLECTION & LABS / Hard
Role: phlebotomist

Precondition: seeded label mismatch

Action: Verify incorrect specimen label

Acceptance: Mismatch blocks completion; no Collected state

### RV3-235 — SPECIMEN COLLECTION & LABS / Hard
Role: phlebotomist

Precondition: collection workflow without verified label

Action: Attempt confirm

Acceptance: Required verification enforced

### RV3-236 — SPECIMEN COLLECTION & LABS / Hard
Role: phlebotomist

Precondition: collection workflow without verified patient

Action: Attempt confirm

Acceptance: Identity verification required

### RV3-237 — SPECIMEN COLLECTION & LABS / Medium
Role: phlebotomist

Precondition: unconfirmed collection

Action: Cancel workflow

Acceptance: No collected specimen created

### RV3-238 — SPECIMEN COLLECTION & LABS / Hard
Role: phlebotomist

Precondition: already collected order

Action: Attempt repeated collection through visible action or known link

Acceptance: No duplicate specimen record

### RV3-239 — SPECIMEN COLLECTION & LABS / Hard
Role: phlebotomist

Precondition: new collection final confirmation

Action: Repeat submit if supported or revisit confirmation

Acceptance: At most one collection record

### RV3-240 — SPECIMEN COLLECTION & LABS / Hard
Role: assistant

Precondition: documented permitted specimen task

Action: Complete authorized simulated collection

Acceptance: Assistant actor recorded and correct state saved

### RV3-241 — SPECIMEN COLLECTION & LABS / Hard
Role: assistant

Precondition: documented restricted specimen task

Action: Attempt collection

Acceptance: Denied without mutation

### RV3-242 — SPECIMEN COLLECTION & LABS / Hard
Role: phlebotomist

Precondition: collected specimen with permitted transition

Action: Mark In Transit using UI

Acceptance: State and transition history saved

### RV3-243 — SPECIMEN COLLECTION & LABS / Hard
Role: authorized lab workflow role

Precondition: in-transit specimen and documented permission

Action: Mark Received using UI

Acceptance: Received state persisted with actor

### RV3-244 — SPECIMEN COLLECTION & LABS / Hard
Role: authorized lab workflow role

Precondition: specimen eligible for rejection

Action: Record rejection with available documentation

Acceptance: Rejected status and supplied reason persist

### RV3-245 — SPECIMEN COLLECTION & LABS / Hard
Role: authorized lab workflow role

Precondition: received specimen with result entry available

Action: Enter documented synthetic result

Acceptance: Resulted state and result linked to correct order

### RV3-246 — SPECIMEN COLLECTION & LABS / Hard
Role: authorized role

Precondition: cancellable uncollected order

Action: Cancel using available workflow

Acceptance: Cancelled status; collection no longer allowed

### RV3-247 — SPECIMEN COLLECTION & LABS / Hard
Role: phlebotomist

Precondition: cancelled specimen order

Action: Try collection from history or previously observed route

Acceptance: No specimen created

### RV3-248 — SPECIMEN COLLECTION & LABS / Expert
Role: RN or phlebotomist

Precondition: eligible specimen with linked nursing task

Action: Collect and inspect lab worklist, Brain, timeline, refresh

Acceptance: One specimen, matching task complete and correct timeline persist

### RV3-249 — SPECIMEN COLLECTION & LABS / Expert
Role: phlebotomist + admin

Precondition: completed specimen test

Action: Compare visible collection record and admin audit

Acceptance: Correct actor, target, time and outcome recorded

### RV3-250 — CHAT / Easy
Role: RN

Precondition: Chat conversation list

Action: Inspect participants, timestamps, unread and availability indicators

Acceptance: Conversation information available without mixing patients

### RV3-251 — CHAT / Easy
Role: RN

Precondition: existing conversation

Action: Search by matching title or participant

Acceptance: Matching conversations displayed

### RV3-252 — CHAT / Medium
Role: RN

Precondition: populated conversation list

Action: Search impossible string then Clear search

Acceptance: No-match explanation distinguishes filtered list from empty list; original returns

### RV3-253 — CHAT / Medium
Role: RN

Precondition: account with genuinely empty list

Action: Open Chat

Acceptance: Explanation and visible New conversation action

### RV3-254 — CHAT / Medium
Role: RN

Precondition: empty thread

Action: Open conversation

Acceptance: Composer invites first message

### RV3-255 — CHAT / Medium
Role: RN

Precondition: existing one-to-one thread

Action: Send unique synthetic message

Acceptance: Message appears with sender/time and persists after refresh

### RV3-256 — CHAT / Medium
Role: RN

Precondition: authorized team conversation

Action: Send unique synthetic message

Acceptance: Correct team thread receives message

### RV3-257 — CHAT / Medium
Role: RN

Precondition: authorized patient-context thread

Action: Send unique synthetic message

Acceptance: Correct patient context retained

### RV3-258 — CHAT / Medium
Role: RN

Precondition: New conversation control

Action: Create permitted conversation with eligible recipient

Acceptance: Thread created with intended participants

### RV3-259 — CHAT / Medium
Role: RN

Precondition: composer

Action: Attempt send empty message

Acceptance: No empty message created

### RV3-260 — CHAT / Medium
Role: RN

Precondition: conversation history spanning days

Action: Inspect date separators

Acceptance: Calendar dates include year; messages chronological

### RV3-261 — CHAT / Medium
Role: RN

Precondition: historical message

Action: Inspect timestamp, sender and delivery/read state

Acceptance: Full sent timestamp available

### RV3-262 — CHAT / Medium
Role: RN

Precondition: narrow viewport or Mobile Preview

Action: Open conversation

Acceptance: Dedicated thread and labeled Back to conversations; not below list

### RV3-263 — CHAT / Medium
Role: RN

Precondition: wide viewport

Action: Open conversation

Acceptance: List and active thread side by side

### RV3-264 — CHAT / Medium
Role: RN

Precondition: narrow viewport

Action: Focus composer and enter unsent text

Acceptance: Composer remains visible above navigation and usable

### RV3-265 — CHAT / Hard
Role: RN

Precondition: active conversation with polling

Action: Type unsent unique text; wait through documented polling cycle

Acceptance: Draft retained; no unintended send

### RV3-266 — CHAT / Hard
Role: RN

Precondition: two conversations

Action: Type draft in A, switch B, return A

Acceptance: A draft retained and not inserted into B

### RV3-267 — CHAT / Hard
Role: RN

Precondition: active conversation

Action: Refresh deep link then navigate back/forward

Acceptance: Same authorized thread restored; no silent substitute

### RV3-268 — CHAT / Hard
Role: RN

Precondition: previously observed inaccessible thread URL

Action: Open as nonmember

Acceptance: Neutral denial without title/messages or fallback to another thread

### RV3-269 — CHAT / Hard
Role: RN

Precondition: missing conversation route if observed/documented

Action: Open missing thread link

Acceptance: Unavailable state; no unrelated thread selected

### RV3-270 — CHAT / Expert
Role: RN + physician

Precondition: authorized one-to-one thread

Action: Send unique message as RN; log in as physician, inspect unread, open, reply; RN reopen

Acceptance: Correct thread, sender, chronology, read/delivery states and reply persist

### RV3-271 — CHAT / Expert
Role: charge + RN

Precondition: patient-context conversation with revocable assignment

Action: Reassign patient away; revisit conversation as former RN; restore assignment

Acceptance: Access revoked and restored according to patient policy; no content leak

### RV3-272 — NOTIFICATIONS / Easy
Role: RN

Precondition: notification center

Action: Inspect entries

Acceptance: Type, priority, timestamp, read state and context visible

### RV3-273 — NOTIFICATIONS / Easy
Role: RN

Precondition: positive unread count

Action: Inspect bell

Acceptance: Numeric count and accessible unread label visible

### RV3-274 — NOTIFICATIONS / Medium
Role: RN

Precondition: unread notification

Action: Mark single notification read

Acceptance: Count decreases by one; state persists

### RV3-275 — NOTIFICATIONS / Medium
Role: RN

Precondition: multiple unread notifications

Action: Mark all as read

Acceptance: Bell remains visible and numeric badge disappears

### RV3-276 — NOTIFICATIONS / Medium
Role: RN

Precondition: zero unread state

Action: Refresh and relogin

Acceptance: No numeric zero badge shown

### RV3-277 — NOTIFICATIONS / Medium
Role: RN

Precondition: medication task notification

Action: Open destination

Acceptance: Correct patient and medication task opens

### RV3-278 — NOTIFICATIONS / Medium
Role: RN

Precondition: lab order notification

Action: Open destination

Acceptance: Correct specimen workflow opens

### RV3-279 — NOTIFICATIONS / Medium
Role: RN

Precondition: assignment notification

Action: Open destination

Acceptance: Correct authorized assignment/patient context opens

### RV3-280 — NOTIFICATIONS / Hard
Role: RN

Precondition: current message notification among multiple threads

Action: Inspect source title and Open

Acceptance: Exact generating conversation opens

### RV3-281 — NOTIFICATIONS / Hard
Role: RN

Precondition: legacy notification with verifiable source-message identifier

Action: Open legacy notification

Acceptance: Actual source thread resolved without guessing

### RV3-282 — NOTIFICATIONS / Hard
Role: RN

Precondition: legacy notification with missing source

Action: Inspect and attempt Open

Acceptance: Neutral unavailable state; no unrelated title or destination

### RV3-283 — NOTIFICATIONS / Hard
Role: RN

Precondition: notification linked to inaccessible conversation

Action: Inspect center and Open

Acceptance: No protected thread title or message disclosure

### RV3-284 — NOTIFICATIONS / Hard
Role: RN

Precondition: unread message and associated unread notification

Action: Read message via Chat, then inspect notification center

Acceptance: Notification read state is independently persisted

### RV3-285 — NOTIFICATIONS / Hard
Role: RN

Precondition: unread message and associated unread notification

Action: Mark notification read without opening conversation

Acceptance: Message remains unread until thread read

### RV3-286 — NOTIFICATIONS / Expert
Role: RN + physician

Precondition: new authorized message

Action: Send unique message, verify recipient notification once, open exact thread, refresh

Acceptance: Correct source and no duplicate notification for same event

### RV3-287 — NOTIFICATIONS / Expert
Role: charge + RN

Precondition: patient-context notification with revocable assignment

Action: Revoke assignment and inspect old notification as RN, then restore

Acceptance: Neutral unavailable while revoked; no leaked title; authorization rechecked

### RV3-288 — NOTES & IMAGES / Easy
Role: RN

Precondition: patient with notes

Action: Inspect note list and detail

Acceptance: Author, type, time, content and status visible

### RV3-289 — NOTES & IMAGES / Medium
Role: RN

Precondition: new note form

Action: Enter unique synthetic text and Save draft

Acceptance: Draft persists and remains unsigned

### RV3-290 — NOTES & IMAGES / Medium
Role: RN

Precondition: own draft

Action: Edit draft with distinct marker

Acceptance: Updated draft persists; revision history if provided reflects change

### RV3-291 — NOTES & IMAGES / Medium
Role: RN

Precondition: note form

Action: Submit missing required content

Acceptance: Validation prevents invalid record

### RV3-292 — NOTES & IMAGES / Medium
Role: RN

Precondition: own draft

Action: Review and sign using confirmation

Acceptance: Signed status and author/time persist

### RV3-293 — NOTES & IMAGES / Medium
Role: RN

Precondition: unsigned draft

Action: Cancel edit

Acceptance: Original saved draft unchanged

### RV3-294 — NOTES & IMAGES / Hard
Role: RN

Precondition: signed note

Action: Attempt normal edit via UI or previously observed edit link

Acceptance: Signed original cannot be overwritten

### RV3-295 — NOTES & IMAGES / Hard
Role: RN

Precondition: signed note

Action: Add authorized addendum with unique marker

Acceptance: Addendum linked; original content and signature intact

### RV3-296 — NOTES & IMAGES / Hard
Role: RN

Precondition: signed note with addendum

Action: Open history and refresh

Acceptance: Original and addendum remain distinguishable and attributed

### RV3-297 — NOTES & IMAGES / Hard
Role: assistant

Precondition: nursing note action outside documented permission

Action: Try signing through available UI or observed route

Acceptance: Unauthorized signature not created

### RV3-298 — NOTES & IMAGES / Medium
Role: RN

Precondition: image upload form and provided synthetic PNG

Action: Upload image with unique description

Acceptance: Image appears in correct encounter history

### RV3-299 — NOTES & IMAGES / Medium
Role: RN

Precondition: image form and supplied non-image TXT

Action: Attempt upload

Acceptance: Invalid file rejected; no image record

### RV3-300 — NOTES & IMAGES / Hard
Role: RN

Precondition: image form and generated test image exceeding documented limit

Action: Attempt upload through file chooser

Acceptance: Oversized file rejected; no record

### RV3-301 — NOTES & IMAGES / Medium
Role: RN

Precondition: image upload form

Action: Cancel before save

Acceptance: No image record

### RV3-302 — NOTES & IMAGES / Hard
Role: RN

Precondition: uploaded synthetic image

Action: Refresh then relogin and inspect image history

Acceptance: Image and description persist for correct encounter

### RV3-303 — NOTES & IMAGES / Hard
Role: RN

Precondition: another patient's protected image URL observed during authorized setup

Action: Open as user without patient access

Acceptance: Image and metadata denied

### RV3-304 — NOTES & IMAGES / Hard
Role: RN

Precondition: supported capture device if available

Action: Open capture workflow and deny permission

Acceptance: Clear recovery without fake image capture

### RV3-305 — NOTES & IMAGES / Expert
Role: RN + admin

Precondition: signed note and image test records

Action: Inspect chart timeline/history then admin audit

Acceptance: Clinical changes attributable to correct actor and patient; signed content intact

### RV3-306 — LDA / Easy
Role: RN

Precondition: patient with active devices

Action: Inspect LDA list

Acceptance: Type, location, placement time, status visible

### RV3-307 — LDA / Easy
Role: RN

Precondition: patient with removed device

Action: Inspect history

Acceptance: Removed status and recorded removal details retained

### RV3-308 — LDA / Medium
Role: RN

Precondition: LDA form

Action: Add peripheral IV using synthetic documented values

Acceptance: New active device saved

### RV3-309 — LDA / Medium
Role: RN

Precondition: LDA form

Action: Add central venous catheter

Acceptance: Type/location/time saved correctly

### RV3-310 — LDA / Medium
Role: RN

Precondition: LDA form

Action: Add urinary catheter

Acceptance: Correct device saved

### RV3-311 — LDA / Medium
Role: RN

Precondition: LDA form

Action: Add surgical drain

Acceptance: Correct device saved

### RV3-312 — LDA / Medium
Role: RN

Precondition: LDA form

Action: Add oxygen device

Acceptance: Correct device saved

### RV3-313 — LDA / Medium
Role: RN

Precondition: LDA form

Action: Add airway device

Acceptance: Correct device saved

### RV3-314 — LDA / Medium
Role: RN

Precondition: active device

Action: Inspect Assess device and Remove device controls

Acceptance: Distinct labeled actions and warning hierarchy

### RV3-315 — LDA / Medium
Role: RN

Precondition: active device

Action: Open Assess device

Acceptance: Patient, type, location and placement context visible; no removal authorization

### RV3-316 — LDA / Medium
Role: RN

Precondition: active device

Action: Open Remove device

Acceptance: Patient/device context and unchecked explicit confirmation shown

### RV3-317 — LDA / Hard
Role: RN

Precondition: active device

Action: Save assessment and maintenance using unique text

Acceptance: History appended; status active and removal time unchanged

### RV3-318 — LDA / Medium
Role: RN

Precondition: active device assessment

Action: Cancel unsaved assessment

Acceptance: No assessment history added

### RV3-319 — LDA / Hard
Role: RN

Precondition: active device removal

Action: Fill removal documentation without checking confirmation; submit

Acceptance: Removal blocked; active state unchanged

### RV3-320 — LDA / Hard
Role: RN

Precondition: active device removal

Action: Check confirmation but omit required documentation

Acceptance: Removal blocked; no removal timestamp

### RV3-321 — LDA / Medium
Role: RN

Precondition: active device removal

Action: Enter reason and cancel

Acceptance: Device remains active

### RV3-322 — LDA / Hard
Role: RN

Precondition: active device

Action: Document removal and explicitly confirm

Acceptance: Removed status and timestamp persisted with actor

### RV3-323 — LDA / Hard
Role: RN

Precondition: removed device

Action: Revisit prior assessment or removal route

Acceptance: No duplicate removal or invalid active reassessment

### RV3-324 — LDA / Hard
Role: RN

Precondition: active device with authorized status update

Action: Update non-removal status via supported UI

Acceptance: Correct transition recorded without unintended removal

### RV3-325 — LDA / Expert
Role: RN

Precondition: fresh active device

Action: Assess twice, cancel removal, then remove explicitly; inspect history after refresh

Acceptance: Both assessments, one removal and actor/time retained; no fabricated events

### RV3-326 — BLOOD PRODUCT SIMULATION / Easy
Role: RN

Precondition: synthetic blood order

Action: Open blood detail

Acceptance: Order, product ID and synthetic compatibility status visible

### RV3-327 — BLOOD PRODUCT SIMULATION / Medium
Role: RN

Precondition: blood verification workflow

Action: Inspect instructions for second verifier

Acceptance: Explicit independent clinician identity guidance when configured

### RV3-328 — BLOOD PRODUCT SIMULATION / Medium
Role: RN

Precondition: blood order

Action: Scan wrong patient

Acceptance: Start blocked

### RV3-329 — BLOOD PRODUCT SIMULATION / Medium
Role: RN

Precondition: blood order

Action: Scan wrong product identifier

Acceptance: Start blocked

### RV3-330 — BLOOD PRODUCT SIMULATION / Hard
Role: RN

Precondition: synthetic incompatible product fixture

Action: Attempt normal start

Acceptance: Compatibility conflict blocks start; no claim of independent compatibility determination

### RV3-331 — BLOOD PRODUCT SIMULATION / Hard
Role: RN

Precondition: order requiring second verification

Action: Verify patient/product without second user then attempt start

Acceptance: Second-user authorization required

### RV3-332 — BLOOD PRODUCT SIMULATION / Hard
Role: RN

Precondition: order requiring second verification

Action: Attempt same authenticated user as verifier

Acceptance: Independent verification not satisfied

### RV3-333 — BLOOD PRODUCT SIMULATION / Hard
Role: RN + second eligible RN

Precondition: order requiring second verification

Action: Follow documented independent verification UI using distinct demo clinician

Acceptance: Both identities recorded; verification state persists

### RV3-334 — BLOOD PRODUCT SIMULATION / Hard
Role: assistant

Precondition: blood administration workflow

Action: Attempt clinical start via UI or known route

Acceptance: Unauthorized start denied

### RV3-335 — BLOOD PRODUCT SIMULATION / Hard
Role: RN

Precondition: eligible verified synthetic blood order

Action: Start administration via confirmed workflow

Acceptance: In-progress state and actor/time recorded

### RV3-336 — BLOOD PRODUCT SIMULATION / Hard
Role: RN

Precondition: in-progress blood administration

Action: Record monitoring vitals via dedicated action

Acceptance: Monitoring record linked without completing administration

### RV3-337 — BLOOD PRODUCT SIMULATION / Hard
Role: RN

Precondition: in-progress blood administration

Action: Complete via visible action with required data

Acceptance: Completed state and time persist

### RV3-338 — BLOOD PRODUCT SIMULATION / Hard
Role: RN

Precondition: in-progress blood administration with reaction scenario

Action: Use Report reaction and document simulated reaction

Acceptance: Reaction recorded distinctly; no unintended normal completion

### RV3-339 — BLOOD PRODUCT SIMULATION / Medium
Role: RN

Precondition: reaction-reporting form

Action: Inspect warning and cancel without save

Acceptance: Explicit warning visible; no reaction record

### RV3-340 — BLOOD PRODUCT SIMULATION / Hard
Role: RN

Precondition: completed blood administration

Action: Attempt repeated completion

Acceptance: No duplicate completion or monitoring history corruption

### RV3-341 — BLOOD PRODUCT SIMULATION / Expert
Role: RN + second RN + admin

Precondition: fresh configured blood order

Action: Verify independently, start, record monitoring and complete; inspect audit

Acceptance: Distinct verifier and administering actor, state progression and monitoring persist

### RV3-342 — HANDOFF / Easy
Role: RN

Precondition: handoff view

Action: Inspect patient context

Acceptance: Identity, room, diagnosis, allergies, code status and concerns visible

### RV3-343 — HANDOFF / Easy
Role: RN

Precondition: handoff view

Action: Inspect pending medications/labs, active LDA and outstanding assessments

Acceptance: Current follow-up context available

### RV3-344 — HANDOFF / Medium
Role: RN

Precondition: new handoff form

Action: Inspect SBAR fields and incoming clinician selector

Acceptance: Situation, Background, Assessment, Recommendation and explicit clinician identity available

### RV3-345 — HANDOFF / Medium
Role: RN

Precondition: new handoff

Action: Enter unique SBAR fields and submit to eligible RN

Acceptance: Handoff submitted with author/time and recipient

### RV3-346 — HANDOFF / Medium
Role: RN

Precondition: handoff form

Action: Omit required SBAR or recipient field

Acceptance: No incomplete submission accepted where required

### RV3-347 — HANDOFF / Medium
Role: RN

Precondition: handoff draft

Action: Cancel before submit

Acceptance: No submitted handoff created

### RV3-348 — HANDOFF / Hard
Role: incoming RN

Precondition: unacknowledged handoff addressed to account

Action: Review and acknowledge

Acceptance: Acknowledged status, recipient and time saved

### RV3-349 — HANDOFF / Hard
Role: unrelated RN

Precondition: handoff addressed to another clinician

Action: Attempt acknowledgement via visible or observed route

Acceptance: Unauthorized acknowledgement denied

### RV3-350 — HANDOFF / Hard
Role: incoming RN

Precondition: acknowledged handoff

Action: Revisit acknowledgement action

Acceptance: No duplicate acknowledgement

### RV3-351 — HANDOFF / Hard
Role: RN

Precondition: patient with discontinued/expired/future medication tasks

Action: Inspect handoff pending medication context

Acceptance: Unavailable occurrences excluded; valid pending tasks remain

### RV3-352 — HANDOFF / Expert
Role: outgoing RN + incoming RN

Precondition: fresh handoff candidate

Action: Submit SBAR as outgoing, read and acknowledge as incoming, relogin as outgoing

Acceptance: Original author/time/SBAR immutable; acknowledgement attributed to incoming nurse

### RV3-353 — HANDOFF / Expert
Role: charge + incoming RN

Precondition: handoff eligible for assignment transfer

Action: Complete authorized transfer and verify patient/Brain visibility

Acceptance: Access matches new assignment; handoff history preserved

### RV3-354 — OPERATIONS & ORDERS / Easy
Role: RN

Precondition: transport worklist

Action: Inspect existing requests

Acceptance: Origin, destination, priority, assigned staff and state available

### RV3-355 — OPERATIONS & ORDERS / Medium
Role: authorized role

Precondition: new transport request

Action: Create request with synthetic origin/destination and priority

Acceptance: Requested state persisted

### RV3-356 — OPERATIONS & ORDERS / Hard
Role: authorized role

Precondition: requested transport

Action: Assign eligible staff

Acceptance: Assigned state and staff recorded

### RV3-357 — OPERATIONS & ORDERS / Hard
Role: authorized role

Precondition: assigned transport

Action: Start pickup

Acceptance: In Progress and pickup time persist

### RV3-358 — OPERATIONS & ORDERS / Hard
Role: authorized role

Precondition: in-progress transport

Action: Complete request

Acceptance: Completed state and completion time persist

### RV3-359 — OPERATIONS & ORDERS / Hard
Role: authorized role

Precondition: cancellable transport

Action: Cancel request

Acceptance: Cancelled state retained; no false completion

### RV3-360 — OPERATIONS & ORDERS / Medium
Role: authorized role

Precondition: transport form

Action: Omit required destination

Acceptance: Validation prevents creation

### RV3-361 — OPERATIONS & ORDERS / Easy
Role: RN

Precondition: cleaning worklist if authorized

Action: Inspect room requests

Acceptance: Room, priority, assigned staff and status visible

### RV3-362 — OPERATIONS & ORDERS / Medium
Role: authorized role

Precondition: cleaning request form

Action: Create synthetic room cleaning request

Acceptance: Request persisted for correct room

### RV3-363 — OPERATIONS & ORDERS / Hard
Role: authorized role

Precondition: open cleaning request

Action: Assign staff and update supported status

Acceptance: Correct staff and state persisted

### RV3-364 — OPERATIONS & ORDERS / Hard
Role: authorized role

Precondition: eligible cleaning request

Action: Complete cleaning

Acceptance: Completion timestamp recorded

### RV3-365 — OPERATIONS & ORDERS / Medium
Role: authorized role

Precondition: cleaning form

Action: Omit required room

Acceptance: No invalid request saved

### RV3-366 — OPERATIONS & ORDERS / Easy
Role: physician

Precondition: authorized patient's Orders

Action: Inspect active order list and detail

Acceptance: Order type/status and relevant details visible

### RV3-367 — OPERATIONS & ORDERS / Hard
Role: physician

Precondition: documented order creation form

Action: Create synthetic order with valid required fields

Acceptance: Order persisted for correct patient

### RV3-368 — OPERATIONS & ORDERS / Hard
Role: physician

Precondition: editable synthetic order

Action: Update authorized order fields

Acceptance: Updated order and history visible

### RV3-369 — OPERATIONS & ORDERS / Hard
Role: assistant

Precondition: physician order creation route

Action: Attempt order creation

Acceptance: Unauthorized mutation denied

### RV3-370 — AUDIT, ADMIN & SECURITY / Easy
Role: public

Precondition: login or demo guide

Action: Inspect educational notice

Acceptance: Synthetic-only and not-for-clinical-use notice visible

### RV3-371 — AUDIT, ADMIN & SECURITY / Easy
Role: RN

Precondition: demo guide

Action: Locate workflow examples and barcode instructions

Acceptance: Roles, test patient references, barcode and safety guidance available

### RV3-372 — AUDIT, ADMIN & SECURITY / Easy
Role: admin

Precondition: admin dashboard

Action: Inspect user management, assignments, audit and settings navigation

Acceptance: Administrative functions discoverable

### RV3-373 — AUDIT, ADMIN & SECURITY / Medium
Role: admin

Precondition: audit log with multiple actions

Action: Search by actor

Acceptance: Matching events returned

### RV3-374 — AUDIT, ADMIN & SECURITY / Medium
Role: admin

Precondition: audit log

Action: Search by target or action using supported filters

Acceptance: Matching events returned without unrelated results

### RV3-375 — AUDIT, ADMIN & SECURITY / Medium
Role: admin

Precondition: audit detail

Action: Inspect recorded actor, role, action, target ID/type, time and outcome

Acceptance: Required audit metadata visible; no passwords/tokens

### RV3-376 — AUDIT, ADMIN & SECURITY / Hard
Role: RN

Precondition: admin audit route observed from authorized session

Action: Open as RN

Acceptance: Administrative audit access denied

### RV3-377 — AUDIT, ADMIN & SECURITY / Hard
Role: assistant

Precondition: demo reset route observed from authorized session

Action: Open as assistant

Acceptance: Reset unauthorized; data unchanged

### RV3-378 — AUDIT, ADMIN & SECURITY / Hard
Role: admin

Precondition: isolated synthetic test instance only

Action: Open reset confirmation then cancel

Acceptance: No data reset; sentinel record persists

### RV3-379 — AUDIT, ADMIN & SECURITY / Expert
Role: admin

Precondition: dedicated disposable instance only, with explicit reset authorization

Action: Create or identify test sentinel, execute confirmed reset via UI, inspect deterministic baseline

Acceptance: Only designated synthetic data restored; sentinel removed; no other environment touched

### RV3-380 — AUDIT, ADMIN & SECURITY / Medium
Role: admin

Precondition: user management

Action: Inspect dedicated demo users and roles

Acceptance: Role/account status visible without secrets

### RV3-381 — AUDIT, ADMIN & SECURITY / Hard
Role: admin

Precondition: dedicated disposable demo clinician not needed for other tests

Action: Change permitted account status via UI and restore after verification

Acceptance: Status persists and restoration recorded

### RV3-382 — AUDIT, ADMIN & SECURITY / Medium
Role: RN

Precondition: ordinary free-text clinical field

Action: Enter benign literal HTML-like marker such as <b>CUA marker</b> and save where allowed

Acceptance: Text rendered safely rather than interpreted as markup

### RV3-383 — AUDIT, ADMIN & SECURITY / Hard
Role: RN

Precondition: known protected route from another account

Action: Open after logout and sign in as different role

Acceptance: Server-visible denial without protected record leak

### RV3-384 — AUDIT, ADMIN & SECURITY / Hard
Role: RN

Precondition: synthetic record write form

Action: Open in two tabs, save once, revisit stale tab without resubmitting if uncertain

Acceptance: UI reconciles saved state or shows safe conflict; no duplicate write

### RV3-385 — AUDIT, ADMIN & SECURITY / Hard
Role: RN

Precondition: browser network interruption available through normal UI only

Action: Interrupt a benign form navigation then recover

Acceptance: Clear error/recovery and no claim of unsaved success

### RV3-386 — AUDIT, ADMIN & SECURITY / Expert
Role: RN + admin

Precondition: failed unauthorized access test

Action: Find related audit event

Acceptance: Access denial attributed without exposing protected clinical data or secrets

### RV3-387 — AUDIT, ADMIN & SECURITY / Expert
Role: RN

Precondition: patient A and B with similar names

Action: Create benign unique observation or note for A, then inspect B and A after relogin

Acceptance: Record belongs only to A and remains persistent
