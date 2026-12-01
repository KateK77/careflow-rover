# CareFlow Rover version history

This is the dedicated Rover application repository, separate from `careflow-ehr`. Each iteration preserves its complete specification and implementation history.

| Version | Specification | Implementation / reference | Validation |
|---|---|---|---|
| V1 | `description_v1.md` (unaltered original specification) | Original implementation `3c0188af53423771cc0a8391dcda7beb1753efff`; specification archive commit `646f62f`; tag `v1` | `docs/test-results.json`: 86 passing tests |
| V2 | `description_v2.md` (complete standalone product specification) | Tag `v2`; resolve exact SHA with `git rev-parse v2^{commit}` | `docs/test-results-v2.json`: 97 passing tests; `docs/runtime-v2-smoke.json` |

| V3 | `description_v3.md` (complete standalone product specification) | Tag `v3`; resolve exact SHA with `git rev-parse v3^{commit}` | `docs/test-results-v3.json`: 107 passing tests; `docs/runtime-v3-smoke.json` |

V1's local commits are included in the first GitHub push, not recreated as an unrelated project. The V1 tag includes its archived specification and unchanged V1 implementation. The V2 tag contains the updated specification, implementation, migration, regression tests, screenshots, and reports. No history is force-pushed.

## V2 result

- PASS: 97 automated tests, including 16 visible Chromium workflows and 81 backend/integration checks.
- PASS: Django system checks, migration drift check, JavaScript syntax checks, and static asset collection.
- PASS: upgraded local application at `http://127.0.0.1:18081`, login, chart access, typed Brain search, mobile conversation view, and refreshed conversation deep links.
- PASS: 31 existing clinical tables compared equal to the pre-upgrade backup; 41 device legacy snapshots added. Historical observations, device states, assignments, notes, images, and messages were not reset.
- NOT_RUN: physical camera/printing, non-Chromium engines, PostgreSQL concurrency, and hosted production deployment.

The live verification used `charge.demo` because Emily Carter remained assigned to Jordan Nurse01 in both the pre-upgrade backup and current database. Upgrade did not change that assignment. Test-database regressions validate the correction from 84 to 86; the interactive patient's historical 84 values are intentionally not rewritten.

The exact cause of the earlier individual unsaved correction and left-device removal cannot be reconstructed from legacy audit metadata. See `v2-validation.md` for observed evidence, reproduced interface timing defects, and the new safeguards.

## Verify a checkout

```powershell
git log --oneline --decorate
git show v1:description_v1.md
git show v2:description_v2.md
git rev-parse v2^{commit}
git ls-remote origin refs/heads/main refs/tags/v1 refs/tags/v2
```

## V3 result

- PASS: 107 automated tests (85 backend/integration, 22 Chromium browser), no failures, errors, or skips.
- PASS: zero/positive/cleared notification badges; authorized conversation titles and legacy destinations; multi-day messages and draft retention; empty-list and unmatched-search recovery; task actor attribution, including inactive accounts.
- PASS: correction details and dated effective trends; 375/390/768-pixel observation layout; unavailable medication history, pending counts and server-side mutation rejection; all earlier regressions.
- PASS: live V3 at port 18081, 32 clinical tables unchanged, 224 prior audit rows preserved, latest HR 86 and older corrected HR 80 retained. Existing nurse assignment remains Jordan Nurse01.
- PASS: Django checks, migration drift check, JavaScript syntax and static collection. No schema changes required.
- NOT_RUN: physical camera/printing, non-Chromium engines, PostgreSQL concurrency, hosted production deployment.

V3 preserves V1/V2 tags, specifications, reports and screenshots. See `v3-validation.md` for scope and validation details. The annotated `v3` tag identifies the complete release commit without embedding a circular self-referential SHA in its own files.
