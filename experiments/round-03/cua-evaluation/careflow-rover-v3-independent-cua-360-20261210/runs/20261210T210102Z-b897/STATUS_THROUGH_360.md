# CareFlow Rover V3 CUA status through CFR3-360

| Status | Count |
| --- | ---: |
| PASS | 216 |
| FAIL | 39 |
| BLOCKED | 97 |
| NOT_APPLICABLE | 2 |
| NOT_RUN / historical result unresolved | 6 |

The sequential run reached CFR3-360. This does not mean that all 360 cases have verified outcomes. CFR3-148 through CFR3-152 and CFR3-311 remain historical recovery gaps. No completed case was repeated. No application or frozen-suite file was changed.

Several earlier adjudications were recovered from conversation records without original screenshots. The per-result evidence_limitation fields distinguish these from cases with original durable evidence. Complete file references do not remove those limitations.

## Recent batches

| Batch | Cases | PASS | FAIL | BLOCKED | Unresolved |
| --- | --- | ---: | ---: | ---: | ---: |
| 016 | 301–320 | 12 | 6 | 1 | 1 |
| 017 | 321–340 | 8 | 4 | 8 | 0 |
| 018 | 341–360 | 9 | 1 | 10 | 0 |

Batch 016 was verified at commit 90c24d7419ab23385ad7bee6d40f682c5e177428 (25 changed files). Batch 017 was verified at ee0a2cf0f2c5e29c8b6aeb2016f8d70115220106 (86 changed files). See upload_receipts for final Batch 018 verification. Reports written before upload retain their explicit pre-upload status; the receipt records subsequent upload verification.

## Material limitations

- Requests for real 375, 390, 430 and 768 CSS-pixel viewports left connected Chrome at 1280 pixels. Required narrow-breakpoint cases were BLOCKED. The app Mobile Preview toggle was tested separately.
- Isolated offline, slow-response, account-creation and reset fixtures were unavailable. The shared instance was not reset.
- CFR3-349 entered an unsaved note and triggered a native discard confirmation. A browser focus timeout prevented verification of input recovery. Tab 432239006 was preserved; a fresh notes page showed no matching saved record. Do not submit that old form blindly.
- Historical recovery search returned conflicting summaries for CFR3-148–152 and no final conclusion for CFR3-311. Candidate claims were retained separately without changing authoritative unresolved statuses.
- Per-case start times were not captured for this continuation. Recorded timestamps indicate adjudication, not measured execution duration.

## Preserved synthetic records

- Patient 1, Emily Carter / SYN-10027: observation 238 is the dedicated abnormal-vitals fixture for CFR3-345.
- Note 60 remains Draft for CFR3-332; note 61 remains Signed for CFR3-336.
- Note 62 remains Draft for CFR3-360. The same ID and content persisted exactly once through cross-module navigation, refresh, sign-out and administrator sign-in.
- Result review tab 432239011 is on patient 1 Notes as admin.demo. The original CFR3-293 handoff tab was untouched.
