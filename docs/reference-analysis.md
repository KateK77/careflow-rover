# Public reference analysis

Research performed November 16, 2026. No protected documentation, private configuration, proprietary source code, or screenshots were used to reproduce code or artwork.

## Confirmed capabilities

The [Apple listing](https://apps.apple.com/us/app/epic-rover/id583359867) describes mobile clinical review, patient lists, medication administration, specimen collection, vitals, and intake/output. It explicitly states that an institution's choices determine available features. This supports the broad workflow scope, not any exact UI layout or validation logic.

The [Google Play listing](https://play.google.com/store/apps/details?id=com.epic.rover) confirms chart review, medication and specimen workflows, clinical documentation, and clinical collaboration including voice calls. CareFlow does not implement voice calling.

The [University of Iowa Rover page](https://epicsupport.sites.uiowa.edu/epic-resources/rover) publicly links nursing resources for medication administration, flowsheets, specimens, image capture, LDAs, education, orders, and infusion-pump association. Its summary describes bedside specimen labels and documents device workflows as separate institutional resources. These establish workflow categories; CareFlow's state transitions remain original simulation rules.

The [UCHealth configurator](https://www.uchealth.org/employees/epic-rover-configurator/) lists secure chat, MAR, flowsheets, photo capture, summary information including handoff, worklists, specimen collection, and blood scanning. Its authentication instructions demonstrate institution-specific configuration and multifactor authentication. CareFlow uses independent Django demo credentials, not UCHealth authentication.

The [Geisinger mobile-app guide](https://www.geisinger.org/healthcare-professionals/mobile-apps) identifies Rover for nursing and ancillary staff, including messaging, flowsheets, wound images, and Brain. It is a setup overview rather than a bedside procedure specification.

The [Iowa Secure Chat page](https://epicsupport.sites.uiowa.edu/epic-resources/secure-chat) was also opened as a public communication reference. CareFlow models local participant authorization, delivery/read state, and polling; these are not claims about proprietary message transport.

## Institution-dependent functionality

Enabled activity lists, role entitlements, device availability, medication timing windows, barcode formats, required assessments, pump pairing, blood verification policy, and image/consent handling may differ across organizations. Public marketing/setup pages do not establish universal permissions or treatment rules. CareFlow defines its own documented policy.

## Access limitations

Two linked Iowa handouts were attempted and returned HTTP 502 through the research tool:

- Medication administration handout: `https://onbase.healthcare.uiowa.edu/AppNet/docpop/docpop.aspx?clienttype=html&docid=25423875&vieweronlyforsingle=true`
- Specimen collection handout: `https://onbase.healthcare.uiowa.edu/AppNetEP5/docpop/docpop.aspx?clienttype=html&docid=38626789&vieweronlyforsingle=true`

Their detailed contents were not read or inferred as fact. Institution configuration/deep links and login-protected resources were not used to access clinical systems. No public source here is sufficient to reproduce proprietary safety algorithms.

## Original simulation decisions

| Workflow | Records and state | Validation / recovery |
|---|---|---|
| Patient lists | Patient + active encounter + nurse/care-team membership | Assigned access on every API request; refresh after reassignment |
| Brain | Task + history + originating schedule/lab | Derived time states; reasons for defer/complete; linked tasks require actual documentation |
| MAR / barcode | Product, order, occurrence, verification, administration | Exact wristband/product/dose/route; active time-valid order; allergen match; required assessment; no bypass; rescan after five minutes |
| Vitals / flowsheets | Encounter-linked observation sets and structured findings | Bounds, required measurements, preserved correction records, demo warnings |
| Intake/output | Typed entries with volumes and timestamps | Positive bounded volumes; direction/type consistency; rolling totals |
| Specimens | Lab order, one collection, deterministic QR identifier | Start with wristband, validate specimen label, require site, unique collection |
| Chat / notifications | Participants, messages, read relationships, recipient notifications | Membership and patient access both required; generic notification previews |
| Handoff | Immutable author/time and SBAR; recipient acknowledgment | Recipient-only acknowledgment; explicit separate assignment workflow |
| Images / LDAs | Private media and device records | Re-encoded PNG/JPEG upload, bounded dimensions/size, patient access, audited changes |
| Blood | Seeded compatibility flag, two verifier identities, status timestamps | Distinct authenticated authorized users; baseline/monitoring observations; explicit stop/reaction state |
| Peripheral devices | LDA observations and rate-based infusion records | No pump association, device communication, or actual peripheral control |

## Portfolio-specific additions

The desktop preview shell, deterministic public credentials, fixture MRNs, mismatch buttons, scoped reset, state inspection, synthetic operational worklists, automated tests, and CUA-friendly labels are original portfolio features. They are not asserted to be Rover features. All visual assets and CSS are original.

## Engineering references

- [Django 5.2.8 release notes](https://docs.djangoproject.com/en/5.2/releases/5.2.8/) confirm Python 3.14 compatibility in the 5.2 line.
- [Django transactions](https://docs.djangoproject.com/en/5.2/topics/db/transactions/) inform the atomic workflow boundary.
- [Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/) informs secrets, HTTPS/session, host, and production checks.
