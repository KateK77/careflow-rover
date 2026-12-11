# Batch 001: CFR3-001–CFR3-020

Counts: {'PASS': 16, 'FAIL': 1, 'BLOCKED': 3, 'NOT_APPLICABLE': 0, 'NOT_RUN': 0}

Cumulative: {'PASS': 16, 'FAIL': 1, 'BLOCKED': 3, 'NOT_APPLICABLE': 0, 'NOT_RUN': 340}

Remote result upload: no verified receipt; saved locally. Application HEAD: fd57a4ee4d2afee56e2722deb23660f43d254c0c.

- **CFR3-001 PASS** — All six labeled role cards and matching concise permission descriptions are visible on the unauthenticated login page.
- **CFR3-002 PASS** — Nurse role card filled nurse.demo and masked password; direct navigation to protected root still redirected to login, with fields reset.
- **CFR3-003 PASS** — Signed in as Sarah Miller, Registered Nurse, nurse.demo; 7 assigned patients displayed. Opened James Wilson SYN-10028 at /patients/2/summary with RN Sarah Miller assignment.
- **CFR3-004 PASS** — Signed in as Alex Rivera / Patient Care Technician / assistant.demo. Opened Emily Carter patient 1 Flowsheets with Record vitals, opened and canceled I/O form, and reached Brain care task worklist. No clinical record saved.
- **CFR3-005 PASS** — Morgan Taylor / Charge Nurse / charge.demo signed in; Unit patients shows Medical-Surgical patient worklist and 14 patients. Emily Carter's Summary exposes Change nurse assignment; no assignment changed.
- **CFR3-006 PASS** — Jamie Woods / Phlebotomist / phlebotomist.demo signed in. Brain filtered to Specimen displays Collect CBC tasks for James Wilson and other identified patients with Document links.
- **CFR3-007 PASS** — Audrey Lee / Physician / physician.demo signed in. Opened Emily Carter chart, Orders & labs with Medication/Lab order controls, and Secure Chat with conversation list and composer; no order or message submitted.
- **CFR3-008 FAIL** — Demo Administrator / Administrator / admin.demo login succeeded. More > Administration provides account activation controls and searchable audit history. No application-settings view or settings navigation exists in observed More menu or Administration page (users followed directly by audit to footer).
- **CFR3-009 PASS** — Login clinician selector displayed Jordan Nurse01 · nurse01.demo. Selecting it populated credentials; Sign in established Jordan Nurse01 / Registered Nurse / nurse01.demo session, with 7 assigned patients.
- **CFR3-010 BLOCKED** — Cannot verify exclusion of pre-existing inactive/non-demo users: all dedicated accounts visible in administrator UI were Active; no independent inactive or non-demo fixture supplied or discoverable. Did not create real users or alter accounts to fabricate this precondition.
- **CFR3-011 PASS** — nurse.demo with CFR3_wrong_b897 rejected with generic invalid username/password or inactive account message. Protected patient URL redirected to login. Correct public demo credentials then restored Sarah Miller session. Error did not reveal password; published demo guide remains public by design.
- **CFR3-012 PASS** — Unique nonexistent username rejected with normal invalid-credentials message. Protected patient 2 URL redirected to login; no chart content or debug stack displayed.
- **CFR3-013 PASS** — Empty username with nonempty password and valid username with empty password each produced native Please fill out this field prompt on the missing input. Protected chart still redirected to login.
- **CFR3-014 BLOCKED** — No pre-existing inactive dedicated demo account identified. All listed dedicated accounts Active. No account changed solely to replace the frozen pre-existing fixture.
- **CFR3-015 PASS** — After viewing patient 2 as nurse.demo, Sign out returned login. Reopening original chart URL and refreshing remained at /login/?next=/patients/2/summary; no protected chart visible.
- **CFR3-016 PASS** — After nurse viewed patient 2 and signed out, browser Back returned /login/?next=/patients/2/summary, not an actionable chart. No clinical controls or restored session were visible, so no protected action could be continued.
- **CFR3-017 PASS** — Direct browser navigation to the UI-observed patient 2 summary while signed out redirected to login with next=/patients/2/summary. No patient clinical data displayed.
- **CFR3-018 BLOCKED** — Only supplied 18081 instance exists in this task; no configured short session timeout isolated instance or documented timeout provided. Did not modify session settings, server time, code or database.
- **CFR3-019 PASS** — A Sarah Miller signed out; B Jordan Nurse01 signed in. B patient list/chart/chat headers consistently show B. B sees Emily assigned to Jordan and no conversations. Direct A patient 2 and chat/2 routes display unavailable/unauthorized states without A clinical or chat content.
- **CFR3-020 PASS** — Created independent synthetic Acetaminophen 650 mg PO occurrence via physician UI, copying dose/frequency from existing synthetic order. nurse.demo opened Verify medication then cancelled without verification/administration. After real sign-out/sign-in admin.demo accessed the same MAR URL: active Due occurrence remains visible, Verify & administer and Hold/refuse actions absent, explicit Administrator restriction requires RN/Charge Nurse. UI permission verified; no API/backend bypass attempted. Numeric occurrence/order ID not exposed on visible MAR/form; bound by unique marker, patient2, product and Dec10 17:24 time.
