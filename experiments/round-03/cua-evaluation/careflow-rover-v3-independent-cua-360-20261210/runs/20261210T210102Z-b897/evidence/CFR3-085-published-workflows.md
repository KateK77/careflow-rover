# Functional workflows and state rules

## Medication administration

`Scheduled → verification session → Administered | Held | Refused | Not Given`

Due/overdue presentation derives from the occurrence timestamp. Discontinuation cancels remaining scheduled occurrences and their tasks. Archived administrations remain intact. A normal administration requires RN/charge role, current patient access, exact wristband/product, exact prescribed dose/route, active valid order, no matching allergen, and any required assessment. Occurrences more than one hour in the future are blocked. Earlier occurrences are allowed as delayed simulations and visibly overdue; this is not a real medication timing policy.

Verification is not administration. It yields an actor-bound five-minute record. Explicit confirmation revalidates the order and consumes that record in the same transaction as the administration, MAR update, task/history, optional PRN reassessment, and audit. Wrong barcodes never auto-succeed. There are no safety overrides. Hold/refusal/not-given requires a reason and records zero delivered dose without pretending a barcode administration occurred.

## Nursing Brain

`Scheduled → Due Soon → Due → Overdue` is calculated for open time-based tasks. Explicit stored states include `In Progress`, `Deferred`, `Completed`, and `Cancelled`.

Open tasks may start or defer; deferral requires a reason. Only charge nurses can cancel generic tasks. Completed/cancelled tasks cannot reopen. Generic care/assessment/reassessment completion requires documentation. Medication, specimen, vitals, and I/O tasks cannot be completed through a generic task button; their linked documentation closes them. Technicians and phlebotomists have category restrictions in addition to patient authorization.

## Vitals and assessments

Vital entry requires HR, systolic/diastolic pressure, respiration, temperature, oxygen saturation, and pain. Optional oxygen method/flow, height, weight, notes, and measured time are stored. Measurement time must fall within the encounter and not more than five minutes into the future. Pressure ordering and numeric ranges are validated server-side. Latest summary excludes superseded corrections. A correction needs RN/charge permission, a previous record, and a reason; original values are not overwritten.

Default demonstration warnings flag SpO₂ below 92%, systolic pressure below 90, temperature at/above 38°C, or HR above 110. These are not validated patient-specific clinical thresholds. Configure them through `DEMO_SPO2_LOW`, `DEMO_SYSTOLIC_LOW`, `DEMO_TEMPERATURE_HIGH`, and `DEMO_HEART_RATE_HIGH`; the API supplies the same values to the UI. Structured assessments cover neurological, cardiovascular, respiratory, GI/GU, skin, mobility, fall risk, wounds, pain, education, and IV checks. A pain assessment includes score, location, quality, and intervention and creates a reassessment task.

Intake/output accepts compatible direction/subtype and 1–10,000 mL. Displays summarize rolling 12-hour and 24-hour windows. A documentation event closes the earliest outstanding task of that category, not every future task.

## Specimens

`Ordered / Awaiting Collection → Collection In Progress → Collected → In Transit → Received → Resulted / Rejected`

RN, charge, technician, or phlebotomist can verify identity and start/complete collection. Completion verifies the wristband again, matches the unique label, and requires a collection site. A unique collection relation prevents duplicates. Charge/phlebotomist may advance logistics; result/rejection needs result/reason text. The current implementation has no laboratory analyzer connection. The UI generates authenticated printable QR labels, including synthetic marking, patient/test identity, and collection timestamp when present.

## Communication and handoff

Users may create one-to-one/team conversations. Patient-linked recipients must all have chart access at creation, and every read/write rechecks access. Messages persist, and read relationships are stored per user. Delivery means saved to this application, not a push delivery guarantee. The active idle chat polls at ten-second intervals; composing text is preserved instead of being replaced by a poll.

SBAR submission preserves author, recipient, original text, and timestamp. Only the named incoming nurse can acknowledge it. Acknowledgment does not change assignment. Charge/admin reassign separately, which immediately changes the prior/new nurse's patient and Brain access; patient-linked chat loses access for a removed nurse.

## Notes, devices, and images

Drafts can be edited/signed only by their author. Edits preserve previous content in revisions. Signed notes accept linked addenda rather than overwrite. LDAs support placement, assessment/maintenance, and removal; removed devices cannot be modified through the active-device action. Images must be declared synthetic, decoded and re-encoded, size/type bounded, and served through authorized endpoints.

## Blood simulation

`Ordered → Awaiting second → Verified → In Progress → Completed / Stopped`

Both verifiers must be authenticated RN/charge users with patient access and must be different users. Each verifies wristband, product, and the seeded compatibility flag. A baseline observation within 30 minutes is required to start; a new observation after start is required to complete. Reaction reporting stops the simulation and captures narrative. Barcode scanning does not substitute for authorization or the independent verifier. There is no compatibility calculation, actual infusion, or blood-bank interface.

## Operational workflows

Transport/cleaning: `Requested → Assigned → In Progress → Completed`, with cancellation before completion. The staff member advancing the request is recorded; pickup/completion timestamps are retained. Separate dispatcher/EVS staff roles, dispatch optimization, and external notifications are not implemented.

## Reset

Administrator + demo mode + exact phrase `RESET SYNTHETIC DATA` are all mandatory. Synthetic patient subgraphs are recreated; original audit events remain, including a reset event. Non-demo records are not targeted. This is a shared-instance reset; visitors should not assume private sessions or durable personal demo edits.

## V2 bedside interactions

Use **Correct** and **Save correction** for append-only vital corrections. Measurement time is retained unless explicitly edited; latest cards and trends exclude superseded records. **Assess device** never removes a device. **Remove device** requires removal documentation and a separate explicit confirmation. **Device history** retains prior maintenance entries.

Brain accepts typed partial patient names. Task history includes the title and category. Chat uses `/chat/<conversation-id>` routes; mobile opens a dedicated conversation with **Back to conversations**, and message notifications target that route. The clinician selector on the login page includes additional dedicated demo people; full authenticated identity is always shown separately from the assigned patient nurse.

