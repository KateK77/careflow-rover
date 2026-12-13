# CareFlow Rover V3 CUA batch 012

Cases: CFR3-221–CFR3-240. Results: {'FAIL': 4, 'PASS': 10, 'BLOCKED': 6}.

Cumulative: {'PASS': 149, 'FAIL': 26, 'BLOCKED': 58, 'NOT_APPLICABLE': 2, 'NOT_RUN': 125};235 finalized. Next:CFR3-241.

## Findings

- 221: Patient-linked notifications omit associated patient details.
- 230–231: Medication/laboratory notifications open generic patient orders rather than identifying the source task.
- 235: Reopening saved Education draft defaults its type to Nursing.

## Limitations and recovery

- CFR3-223..225: missing frozen legacy/revoked-member fixtures.
- CFR3-234: no isolated enabled external notification preview environment.
- CFR3-238: explicit native validation message not captured; empty note not created.
- CFR3-239: native confirm acceptance/control timeout; independent read verified A retained but cancellation completion not established.
- CFR3-230 and231 notifications opened correct patient generic order list but did not resolve a specific source task.
- Prior original evidence gaps21..37 and121..137 remain;148..152 pending recovery.

Both temporary patient2 nurse reassignments were restored to Sarah Miller.
Signed note240 retained exact reviewed text and author/time after reload.
No application code, frozen cases, or completed case statuses were changed.

| Test | Status | Observation |
|---|---|---|
| CFR3-221 | FAIL | Sarah's notification center shows type, full timestamp, Routine priority, read/Mark read state and destination links. However patient-linked order notices (links /patients/6/orders and /patients/2/orders) all use generic Simulated order updated with no visible patient name/MRN or specific originating workflow/order identity in the notification. No detail action exposes those properties; only Open and Mark read are provided. Multiple priority levels were not available in the inspected fixture, so that coverage remains unverified. |
| CFR3-222 | PASS | Opened the current-route New secure message notification titled CFR3-195 three-person synthetic team (Dec11 23:32). It navigated to /chat/9 with that exact title, three expected members and the original uniquely marked message. Refresh retained /chat/9 and the same title/content, rather than first-listed James Wilson. No new message was sent. |
| CFR3-223 | BLOCKED | Available notification list exposes direct /chat/12 and /chat/9 current routes and order routes. No provided legacy notification with a verifiable source-message ID is bound or visible. A current-route notification cannot establish legacy ID resolution; no API/database fixture was fabricated. |
| CFR3-224 | BLOCKED | No supplied legacy notification referencing a missing source message is available. The observed message notifications have existing current-route conversations. Nothing was deleted or modified to manufacture a missing source; neutral missing-source rendering remains unverified. |
| CFR3-225 | BLOCKED | No preconfigured notification from a conversation with revoked membership is supplied or identifiable in the available notification list. Current source threads remain authorized. Nonmember direct-link testing is a different fixture and was not substituted for prior-member notification privacy. |
| CFR3-226 | PASS | Dedicated James Wilson conversation18 notification was visible to Sarah before revocation. Charge nurse reassigned patient2 from Sarah(id1) to Jordan Nurse01(id7); Sarah notification center omitted the patient conversation and direct /chat/18 showed Conversation unavailable without selecting another thread. Original Sarah assignment was restored and UI verified; Sarah notification and exact source message became accessible again. |
| CFR3-227 | PASS | After Sarah logout, nurse02.demo displayed only its two authorized conversation17 notifications. Visiting Sarah old /chat/18 notification destination returned Conversation unavailable; Sarah patient conversation title/content was absent and no other thread selected. |
| CFR3-228 | PASS | Dedicated conversation19 message sent once by nurse02.demo to Sarah showed Delivered. Sarah only marked its notification read without opening the thread; reload preserved notification Read and unread count12->11. Sender reopened conversation19 and exact message remained Delivered, not Read. |
| CFR3-229 | PASS | Dedicated conversation20 message was Delivered and Sarah corresponding notification unread (12 total). Sarah directly opened /chat/20 and exact message became Read. Returning to notification center retained Mark read for conversation20 and12 unread; read states remained independent. |
| CFR3-230 | FAIL | A dedicated Acetaminophen650mg order with CFR3-230 frequency/indication marker generated one new notification at18:25. Open reached correct James Wilson patient2 but only generic /patients/2/orders listing: no source order identifier, selection, focus, or task destination. Several same-name Acetaminophen orders were listed together, so the notification did not resolve the corresponding individual medication/task. |
| CFR3-231 | FAIL | Created exclusive lab order CFR3-231 A01 synthetic CBC notification target, specimen SPC-SYN-e625a01998df for James Wilson. Its18:26 notification Open reached generic /patients/2/orders rather than the specific specimen collection task; target appeared among multiple lab/medication rows without source selection, focus or identifier in notification. |
| CFR3-232 | PASS | A new dedicated patient2 reassignment from Sarah to Jordan Nurse01 generated a New patient assignment notification at18:28 in nurse01.demo. Its Open reached James Wilson SYN-10028 summary showing RN Jordan Nurse01, consistent with actual assignment and documented relevant-assignment notifications. Charge restored original Sarah assignment and verified UI afterward. |
| CFR3-233 | PASS | One dedicated message was sent to conversation21. Source page reloaded twice retained exactly one message. Sarah notification center initially and after two reloads contained exactly one matching CFR3-233 notification, with unchanged16 unread total. |
| CFR3-234 | BLOCKED | Required isolated environment with enabled external browser notification previews is not provisioned. Available browser is the single connected Chrome extension, exposing tab UI rather than OS notification surfaces. No external preview was observed or substituted with authorized in-app content. |
| CFR3-235 | FAIL | Created dedicated Education note for James Wilson and saved Draft. Reload retained Draft, Education, Sarah Miller, Dec12 18:32 and exact content under current admission. Reopening Edit draft incorrectly selected Nursing instead of saved Education. Cancelled without saving this mismatch. |
| CFR3-236 | PASS | Created independent Nursing draft version A for James Wilson. Edit draft saved version B SAVED UPDATE. Reload retained exact version B content and Draft status with Sarah author; no signature was applied. |
| CFR3-237 | PASS | Created independent version A ORIGINAL at18:34, saved version B REVISED at18:35, then opened Revision history. History showed exact prior A text with Sarah Miller and18:35 revision time; current note retained exact B text with author/time. One actual edit produced one prior-version entry, with no invented additional versions. |
| CFR3-238 | BLOCKED | Attempted Save draft with empty required content. Form remained open and focused content; no in-page validation message or native validation text was captured in screenshot/DOM. Cancelled and reloaded: same four nonempty notes, no empty record. Explicit validation wording could not be verified through available UI evidence. |
| CFR3-239 | BLOCKED | Saved independent draft A, entered unsaved B, clicked Cancel. Native confirm was reported; accepting it timed out in browser focus emulation and original tab became unresponsive. A new tab reopened notes and confirmed exact A remains and B absent. Final cancellation-dialog completion could not be verified, so no PASS claimed. |
| CFR3-240 | PASS | Created exclusive complete draft and reviewed exact FINAL REVIEW VERSION content. Opened Sign note, checked Confirm signature and submitted once. Reload showed Signed, Sarah Miller, Dec12 18:39, unchanged reviewed content and addendum/history controls. Revision history retained the same signed version with Sarah and18:39 time. |
