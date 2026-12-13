# CareFlow Rover batch 013 partial checkpoint

Planned cases:241–260. Finalized:241–250 (9 PASS,1 FAIL). Case251 remains in progress;252–260 unstarted.

Cumulative:158 PASS,27 FAIL,58 BLOCKED,2 NOT_APPLICABLE,115 NOT_RUN (including in-progress251 and recovery-pending148–152).

CFR3-247 defect: a stale signature confirmation silently signed the newer draft text without renewed review. Original stale text did not overwrite the new content.

File chooser251 timed out. After reconnection, UI showed No file chosen and No clinical images yet. No upload was submitted. Await extension upload setup; do not infer image failures or repeat completed notes.

| Test | Status | Observation |
|---|---|---|
| CFR3-241 | PASS | Created dedicated CFR3-241 draft, opened signature confirmation and clicked Cancel without confirming. Reload retained exact content and Draft status. Revision history showed No previous revisions, with no signature record. |
| CFR3-242 | PASS | Created dedicated draft and retained its Edit draft form in second tab. Signed original in first tab, then submitted STALE OVERWRITE ATTEMPT from old form. UI rejected with Signed notes are immutable. Create an addendum. Reload preserved Signed and exact ORIGINAL TO SIGN content. |
| CFR3-243 | PASS | Created and signed exclusive ORIGINAL, then Add addendum saved unique reason/content. Reload displayed separate Draft addendum explicitly Addendum to #50 with Sarah Miller and19:04; original Signed text at19:00 remained unchanged. Independent author/time and linkage preserved. |
| CFR3-244 | PASS | Created and signed exclusive CFR3-244 ORIGINAL. Empty Add addendum Save draft remained in required content field without saving. Cancelled untouched form and reloaded: original remains Signed, no empty/new addendum created; only prior243 addendum remains. |
| CFR3-245 | PASS | Created and signed original note53, added unique ONE then TWO. Documentation history after reload retained TWO19:08, ONE19:07 and unchanged signed ORIGINAL19:07 in reverse chronological order. Both addenda explicitly reference #53 and show Sarah Miller independently; no overwrite. |
| CFR3-246 | PASS | Dedicated Sarah-authored draft was opened via known /patients/2/notes URL as Alex Rivera assistant.demo. UI explicitly stated documentation requires RN, Charge Nurse or Physician, and exposed only Revision history: no Edit/Sign controls. Exact draft content, Sarah author and Draft state were unchanged. |
| CFR3-247 | FAIL | Both tabs held dedicated draft A. B opened old A signature confirmation; A saved VERSION B NEW CONTENT REQUIRES REVIEW. B submitted stale confirmation and silently signed current B, without conflict/review warning. Reload retained Signed B. Old A did not overwrite B, but changed content was signed without re-review. |
| CFR3-248 | PASS | Dedicated note58 was signed by Sarah. Logout/relogin preserved exact text, Signed, author and displayed creation19:12. Patient2 timeline and administrator audit both show Note #58 creation19:12 and note_sign19:13 by Sarah Miller with Success. Audit search58 distinguished Note58 from unrelated Message58. |
| CFR3-249 | PASS | Created dedicated patient P note under James Wilson SYN-10028. Olivia Martinez SYN-10029 notes contained only her existing signed nursing note, without the CFR3-249 marker. Returning to P retained the new Draft with exact content and author/time. |
| CFR3-250 | PASS | Patient 2 documentation clearly distinguishes Draft, Signed, and addenda linked to original #53/#50. Opened signed note #57 Revision history, viewed versions A and B with Sarah Miller timestamps, closed and refreshed. All note content/status remained unchanged. |
