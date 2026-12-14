# Batch 002 partial checkpoint: RV3-011–030

Completed RV3-011–017: 5 PASS, 0 FAIL, 2 BLOCKED. RV3-018 was interrupted before login submission when connected Chrome stopped returning screenshots. RV3-018–030 remain NOT_RUN. This partial batch was saved because browser availability prevented continuation; no remaining case was inferred.

| Case | Status | Observation |
| --- | --- | --- |
| RV3-011 | PASS | nurse.demo with intentionally wrong password was rejected with Invalid username or password, or account is inactive. A subsequent visit to observed /brain redirected to /login/?next=/brain. No clinical record write was attempted. |
| RV3-012 | PASS | Submitting both empty fields displayed the browser required-field message Please fill out this field on Username. Visiting /brain afterward still redirected to login. No clinical write was attempted. |
| RV3-013 | PASS | Sarah Miller / Registered Nurse / nurse.demo persisted after browser refresh and subsequent Brain navigation. My patients baseline was 7 assigned patients, 38 overdue tasks, 16 completed tasks. No clinical write action was performed. |
| RV3-014 | PASS | Opened assigned James Wilson / SYN-10028 / patient 2 chart as nurse.demo. Sign out, browser Back and refresh each showed the login page, with final URL /login/?next=/patients/2/summary. Protected chart data was not displayed after sign-out; no clinical writes performed. |
| RV3-015 | PASS | Direct navigation to the previously observed patient 2 summary URL while signed out returned /login/?next=/patients/2/summary with no chart content. No clinical writes performed. |
| RV3-016 | BLOCKED | No documented pre-existing inactive demo account and credentials were available. The inactive login assertion was not executed. Account status was not modified to fabricate this fixture. |
| RV3-017 | BLOCKED | No documented UI session-expiry mechanism or known short-session test fixture was available. Did not substitute sign-out for expiry or alter configuration/time. Reauthentication and duplicate-write behavior on actual expiry remain unverified. |

The existing tab still lists the login URL, but screenshot capture timed out. A fresh tab in the same connected Chrome also timed out. No alternative browser, DOM/Playwright method, script or app API was used. The original 387 protocol requires stopping when connected CUA cannot provide evidence. The previous safe tab is preserved for RV3-018; read live state before resuming. No login was submitted and no patient/order/encounter mutation occurred in RV3-018.

The application's current Windows process/checkout remains subject to the environment.md limitation. Missing inactive/expiry fixtures are not application failures. No account state, clock or configuration was changed.

Upload pending at report creation. The upload receipt records subsequent verification.
