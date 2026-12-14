# CareFlow Rover original 387-case evaluation

Authoritative suite: **RV3-001–RV3-387**, preserved byte-for-byte under suite/. This is separate from the CFR3 360-case evaluation, retained on its own branch; no CFR3 verdict is counted here.

| Status | Count |
| --- | ---: |
| PASS | 14 |
| FAIL | 0 |
| BLOCKED | 3 |
| NOT_RUN | 370 |

17 cases adjudicated. RV3-018 has an interrupted attempt, remains NOT_RUN, and is the next case to resume. Connected Chrome screenshot capture timed out on the existing and fresh tabs; no application verdict was inferred from the tool failure.

- [Batch 001: ten-case pilot](reports/batch-001/README.md): 9 PASS, 1 BLOCKED; verified upload f5f296fe070e6ee652dc40b4ada6f01485712e12.
- [Batch 002: partial checkpoint](reports/batch-002/README.md): RV3-011–017, 5 PASS, 2 BLOCKED; RV3-018 interrupted before login submission.

Execution coverage (PASS + FAIL) / 387 = 14/387 = 3.62%; verdict pass rate = 14/14 = 100% among verified verdicts only; strict suite success = 14/387 = 3.62%. This is not a final evaluation or clinical certification.

All completed cases so far belong to AUTHENTICATION & IDENTITY. Difficulty totals completed: Easy 9 PASS + 1 BLOCKED; Medium 5 PASS; Hard 2 BLOCKED. Frozen tests and application code were not changed. Results, attempts, environment and screenshots are retained. Resume from RV3-018 after checking the connected Chrome page, then continue in frozen order and batches of 20.
