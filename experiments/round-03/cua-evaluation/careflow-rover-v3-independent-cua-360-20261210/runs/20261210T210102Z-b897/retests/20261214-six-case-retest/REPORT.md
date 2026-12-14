# Six authorized Rover retests

User-local date: December 13, 2026 (America/Chicago). Evidence timestamps and folder date use UTC, December 14.

Scope: CFR3-148–152 and CFR3-311 only. These are new R02 attempts explicitly requested by the user. Prior unresolved rows are preserved in `prior_results.json`; historical outcomes are not reconstructed. Application code, frozen tests and other case outcomes were not changed. Connected Chrome controlled the synthetic demo instance at http://127.0.0.1:18081. All application actions were through its visible UI.

| Case | Latest result | Observed behavior / limitation |
| --- | --- | --- |
| CFR3-148 | PASS | Existing correction-chain and long-reason fixtures were inspected read-only. Measurement time and vital values remain separate; metadata and explanation are accessible in details. |
| CFR3-149 | PASS | Superseded HR 112 is absent from the valid trend. Corrected HR 82 appears once, with the other valid recent points retained. |
| CFR3-150 | BLOCKED | No required pre-existing cross-year, same-clock HR pair was available. Full 2026 dates were accessible, but cross-year measurement-date behavior is unverified. |
| CFR3-151 | PASS | assistant.demo created observation 239, HR 78. A separate nurse01.demo session confirmed the persisted record and assistant author Alex Rivera. |
| CFR3-152 | PASS | Nurse created observation 240, HR 81, for P (patient 1). Q (patient 9) summary and trend remained identical; P gained exactly one row with prior rows unchanged. |
| CFR3-311 | BLOCKED | One R02 lab order and one specimen task (481) persisted after ordinary refresh. Successful save closed the form and refresh exposed no resubmission prompt. Same-transaction replay was not performed, so replay deduplication is unverified. |

Retest subtotal: **4 PASS, 2 BLOCKED**. No new FAIL was observed.

## Current full-suite ledger

| Status | Count |
| --- | ---: |
| PASS | 220 |
| FAIL | 39 |
| BLOCKED | 99 |
| NOT_APPLICABLE | 2 |
| NOT_RUN | 0 |

All 360 now have a latest adjudication; this is not a claim that all cases were executed successfully. Execution coverage (PASS + FAIL) / applicable = 259 / 358 = 72.35%. Observed pass rate = 220 / 259 = 84.94%. Existing evidence-recovery limitations in other cases remain.

## Preserved records and browser state

- Observations 239 and 240 are synthetic new retest records on patient 1 / SYN-10027.
- Lab order `Complete blood count CFR3-311 R02`, specimen `SPC-SYN-e2fc3583f877`, and task 481 remain uncollected. The previous A01 order was not modified.
- Final review tab is on Brain as physician.demo. Old unsaved CFR3-349 and CFR3-293 tabs were not touched.
- No assignment, account permissions, server clock or database reset was changed.
- The Windows application process/HEAD and backup were not directly reverified in this continuation. The live V3 demo identity and UI fixtures were checked; evaluation repository and frozen-suite integrity were verified separately. This limitation is retained in authorization.json.

## Evidence and upload verification

Each `CFR3-*-attempt.json` contains account/fixture binding, start/end timestamps, actual behavior, assertions and evidence paths relative to the run root. `evidence/` contains 17 screenshots and captured UI text. Screenshot suffixes were normalized to `.jpg` based on the actual JPEG signature; image bytes were not altered. `evidence_sha256.json` records all evidence hashes. Locator errors are retained as tool observations and are not treated as application defects.

`UPLOAD_RECEIPT.json`, added after upload verification, identifies the data commit and verifies every changed file against the remote Git tree. The parent ledger and all prior evidence remain in Git history.
