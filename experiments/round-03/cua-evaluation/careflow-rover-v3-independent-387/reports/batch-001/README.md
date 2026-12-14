# Original 387-case CUA pilot: RV3-001–010

9 PASS, 0 FAIL, 1 BLOCKED. Remaining 377 NOT_RUN. This report belongs to the original RV3 suite; no CFR3 result was imported.

The original ZIP was verified against every manifest hash and all 387 IDs. User confirmed 18081 as a dedicated synthetic test instance. Existing V3 app repository identity was checked; current Windows process/checkout cannot be read directly from this workspace, as recorded in environment.md.

Only screenshots, CUA pointer/keyboard interactions and browser navigation were used for application execution and evidence. No DOM selectors, Playwright methods, page JavaScript, app APIs or database queries were used. Screenshot cropping excluded the plaintext public demo password from login evidence; password form values remain masked. Original frozen suite files were extracted byte-for-byte.

| Case | Outcome | Observation |
| --- | --- | --- |
| RV3-001 | PASS | Six role cards and the explanatory text visually distinguish Registered Nurse, Patient Care Technician, Charge Nurse, Phlebotomist, Physician and Administrator. Logged-out page; no patient/order/encounter write actions performed. |
| RV3-002 | PASS | RN card populated nurse.demo and a masked password without submitting. Opening the previously observed /brain route redirected to /login/?next=/brain, confirming no authenticated session. No clinical write controls were used. |
| RV3-003 | PASS | The native clinician selector accepted keyboard selection of Jordan Nurse01 and visibly displayed Jordan Nurse01 · nurse01.demo. No sign-in or clinical write was submitted. |
| RV3-004 | BLOCKED | Visible role cards and sampled selector endpoints identify dedicated .demo accounts (Jordan Nurse01 and Demo Administrator). The native popup itself was not captured, and account Active/Inactive state is not displayed on the login selector. No pre-existing inactive/non-demo comparison fixture is documented. Therefore the complete active-only exclusion criterion is unverified. No account activation or clinical data was changed. |
| RV3-005 | PASS | Signed in with nurse.demo selected through the visible RN card. Landing page / displayed Sarah Miller, Registered Nurse, nurse.demo and My patients with 7 assigned patients. Only login/navigation actions were used; no patient, order or encounter form was submitted. |
| RV3-006 | PASS | Explicit assistant.demo login completed. Loaded page showed Alex Rivera, Patient Care Technician, assistant.demo, 14 assigned patients, and Patients/Brain/Scan/Chat/More navigation. No clinical write was submitted. |
| RV3-007 | PASS | charge.demo login displayed Morgan Taylor, Charge Nurse, charge.demo, Unit patients and Patients/Brain/Scan/Chat/More navigation. Login-only workflow; no clinical write submitted. |
| RV3-008 | PASS | phlebotomist.demo login displayed Jamie Woods and Phlebotomist identity. Brain navigation opened; selecting Specimen in the visible category control showed Complete blood count specimen tasks with Document actions. Initial Brain category was All categories, not an automatic specimen-only default. No specimen was collected or clinical record changed. |
| RV3-009 | PASS | physician.demo login displayed Audrey Lee, Physician, physician.demo and My patients with Patients/Brain/Scan/Chat/More navigation. No patient, order or encounter write submitted. |
| RV3-010 | PASS | admin.demo login displayed Demo Administrator and Administrator identity. More showed Administration; opening it reached /admin with Dedicated demo accounts and status controls. No activation, reset, assignment or clinical write was performed. |

## Limits

RV3-004 is BLOCKED: the login selector does not expose Active/Inactive state, its native popup was not captured, and no independent pre-existing inactive/non-demo comparison fixture was available. Selected endpoints and role cards were observed, but complete exclusion behavior was not established. No accounts were deactivated to fabricate this fixture.

Role-login cases establish identity, visible navigation and ordinary UI access only, not comprehensive backend authorization. No patient/order/encounter write actions were performed. Existing records and old unsaved CFR3 tabs were preserved.

Next case: RV3-011. Upload was pending when this report was written; the receipt provides subsequent verification. This is an intermediate pilot report, not a final evaluation.
