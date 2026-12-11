# Batch 002

Range: CFR3-021 to CFR3-040

Counts: {"PASS": 13, "FAIL": 2, "BLOCKED": 5, "NOT_APPLICABLE": 0, "NOT_RUN": 0}

Cumulative: {"PASS": 29, "FAIL": 3, "BLOCKED": 8, "NOT_APPLICABLE": 0, "NOT_RUN": 320}

CFR3-021..037 original evidence files lost; prior adjudications recovered from conversation, not rerun. See recovery-021-037.md.

- CFR3-021: PASS — Sarah Miller / nurse.demo clicked Patients, Brain, Scan, Chat and More sequentially; each page opened and active navigation changed without manual refresh.
- CFR3-022: PASS — Sarah opened patient 2 Summary, MAR, Flowsheets and Orders from visible chart navigation; James Wilson / SYN-10028 identity stayed consistent.
- CFR3-023: PASS — At explicitly set 390 CSS px width and 844 height, patient 2 chart More displayed a clearly labeled vertical menu. Notes, LDA and Handoff opened without horizontal label hunting. Viewport override reset afterward.
- CFR3-024: PASS — Patient 2 CBC SPC-SYN-10028-1 collection form opened and empty form Cancel returned to Orders for James Wilson; same CBC remained Awaiting Collection. No collection submitted.
- CFR3-025: PASS — Opened observed patient 2 Flowsheets URL in address navigation and reloaded; same patient/module. After sign-out that URL redirected to /login/?next=/patients/2/flowsheets.
- CFR3-026: PASS — Patient 2 Summary to MAR, browser Back to Summary and Forward to MAR: URL and selected navigation agreed. Same single Due medication occurrence 201 before/after; no clinical submit. Full-page screenshot attempt timed out; ordinary screenshots recovered.
- CFR3-027: BLOCKED — Patient 2 CBC collection form populated PAT-SYN-10028 with Use correct demo control. Cancel opened native confirmation; accepted once. Browser focus timeout then original tab became unreadable. New read-only tab showed CBC still Awaiting Collection. Required same-tab transition to patient Q and removal of P verification context not verified. No Start collection clicked.
- CFR3-028: BLOCKED — Required RN authorized to patient whose assigned nurse differs was unavailable. Sarah All nurses list=7, Sarah filter=7, Jordan filter=0; patient 1 access denied. Did not substitute Charge Nurse for frozen RN role.
- CFR3-029: PASS — Patient 2 Summary and MAR showed James Wilson, SYN-10028, DOB 1959-02-06, age67, male, room413A, Medical-Surgical, admitted Nov13, Full code and no documented allergies.
- CFR3-030: FAIL — Entire patient 2 Summary inspected and compared to MAR, Flowsheets, Orders, Notes and I/O. Active orders / pending CBC omitted. Other observed data: chief complaint elevated glucose/fatigue, Type2 diabetes/hyperglycemia, no major surgery/no allergies, med201; HR93/BP119-73/T37.1/SpO2 96 matched observation6, team and signed Sarah note matched, 24h I/O0 matched old Nov16 oral300/urine250 outside window, BMP resulted within range. Nursing assessments empty; nonempty assessment comparison unverified.
- CFR3-031: FAIL — Patient 2 timeline exposed only admission Nov16 and order_med Dec10 although vitals/notes/labs exist. Newest/oldest reversed these two correctly and order_med filter excluded admission. Clicking MedicationOrder201 row did not open details. Medication name/dose/route and explicit encounter link missing from event; admission separately identified Encounter2. Three-event-type comparison unverified.
- CFR3-032: BLOCKED — Patient 2 new note typed CFR3_20261210T210102Z-b897_CFR3-032_A01 synthetic unsaved cancellation test. Cancel confirmation accepted once; browser focus error left original tab unreadable, dialog absent. Fresh read-only Notes tab showed only unchanged old signed Sarah note, no marker. Cancel return location unverified. Save Draft never clicked.
- CFR3-033: PASS — Patient2 row showed James Wilson SYN-10028 age67 male room413A Medical-Surgical, Type2 diabetes management, Dr Audrey Lee, RN Sarah Miller, admitted Nov13, Fall risk,6 pending tasks.
- CFR3-034: PASS — Searching James Wilson reduced Sarah visible list from7 to1; James remained and Olivia Martinez excluded.
- CFR3-035: PASS — Searching SYN-10028 returned one James Wilson row; opening it showed matching MRN in chart. Immediate screenshot showed stale prior frame; supplemental stable chart screenshot captured before any next action, not a rerun.
- CFR3-036: PASS — Search 413 returned James Wilson room413A. MRN SYN-10028 does not contain413, establishing room matching rather than only MRN digits.
- CFR3-037: BLOCKED — Charge Morgan Taylor / charge.demo had All units14, Medical-Surgical14, Cardiology0, Orthopedics0, clear14. Required at least two populated authorized units absent. Did not substitute Administrator.
- CFR3-038: PASS — Resumed A01 with fresh read-only full comparison: Sarah7 IDs2..8 (James,Olivia,Robert,Margaret,David,Sophia,William); Jordan7 IDs1,9..14 (Emily,Isabella,Henry,Amelia,Benjamin,Charlotte,Daniel). Every row RN matches selected nurse; sets disjoint and union14. No clinical mutation. Browser scroll timeout recovered with documented CUA scrolling.
- CFR3-039: BLOCKED — Required cross-unit and different-nurse fixture unavailable: charge.demo authorized14 patients are all Medical-Surgical; Cardiology and Orthopedics empty in CFR037. CFR038 confirms two nurse sets but does not supply second unit. Did not weaken test to single-unit intersection.
- CFR3-040: PASS — Changed Name A-Z (Amelia first) to Room ascending (Emily first). Full7 rows read in order412B Emily ID1,420B Isabella ID9,421A Henry ID10,422B Amelia ID11,423A Benjamin ID12,424B Charlotte ID13,425A Daniel ID14. Count7 unchanged; exact same unique patient set, no duplicate or loss.
