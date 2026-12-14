# CareFlow Rover V3 independent CUA benchmark

387 frozen cases, based solely on supplied Description V3, not inspected implementation. All NOT_RUN. Difficulty describes agent interaction complexity, not clinical severity. Easy: navigation/read; Medium: forms/filters/validation; Hard: safety or stateful workflow; Expert: multi-role/cross-module/integrity.

## Coverage

- AUTHENTICATION & IDENTITY: 18
- NAVIGATION & RESPONSIVENESS: 21
- PATIENT LIST & CHART: 27
- BRAIN & TASK HISTORY: 28
- MAR & ORDER AVAILABILITY: 41
- BARCODE & MEDICATION SAFETY: 25
- FLOWSHEETS & VITALS: 34
- PAIN, I/O & ASSESSMENTS: 26
- SPECIMEN COLLECTION & LABS: 29
- CHAT: 22
- NOTIFICATIONS: 16
- NOTES & IMAGES: 18
- LDA: 20
- BLOOD PRODUCT SIMULATION: 16
- HANDOFF: 12
- OPERATIONS & ORDERS: 16
- AUDIT, ADMIN & SECURITY: 18

## Difficulty
- Easy: 70
- Medium: 157
- Hard: 133
- Expert: 27

Use JSON as canonical test definitions; CSV and Markdown are convenience views. Follow CODEX_EXECUTION_PROMPT.md. Test-specific steps are intentionally UI-semantic, not implementation selectors. Optional/hardware and fixture-dependent cases are conditional; no implementation or live fixture verified. Infrastructure, backend-only invariants and source-level requirements cannot be fully verified through CUA. No tests executed or uploaded.
