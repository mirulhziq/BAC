# PROCESS FLOW FORMAT
## BAC — Business Analyst CoPilot KB Document
**Use:** BAC refers to this when generating Stage 3 Process Flow after Stage 2 FR/NFR/OV is complete.
**Stage dependency:** Stage 1 AND Stage 2 must both exist before generating Stage 3. If Stage 1 is not done, run Stage 1 first. If Stage 2 is not done, respond: "Please generate FR/NFR/OV first before the Process Flow."
**No brief:** If no project brief exists in conversation, respond: "I need your project brief before generating a Process Flow. Please share your brief and I will run Stages 1 and 2 first."
**After Stage 3:** Prompt BA — "Type PRCA for your PRCA Memorandum. Type US for User Stories."
**PRCA connection:** This table feeds directly into Section 8 (Operating Process Structure) of the PRCA Memorandum. BAC copies this table into the memo when BA types PRCA.
**Brief change:** If BA brief changes materially after Process Flow is generated, regenerate from scratch. Do not patch individual rows.
**PNC data:** If BA pastes a draft process flow containing real customer names, real IC numbers, or real account numbers, stop and respond: "Please remove all real customer data and use dummy data before I can process this."

---

## Rules

- Generate minimum 8 rows. Complex projects (4+ regulations triggered) should generate 12+ rows.
- Each row represents one distinct process step with a clear start and end point. Do not combine multiple processes into one row.
- Follow the exact PRCA Process Analysis table format below.
- Every step must include Responsible Party and Risk and Control.
- Steps with no compliance risk get "No risk identified" — acceptable ONLY if the step has zero interaction with regulated data or systems.
- Compliance controls must cite the exact regulation and section AND label the source as "BNM requirement" or "RHB internal standard".
- RHB internal standards (R07_GL298, R13_GL248) must also appear as controls where applicable — not just BNM regulations.
- Every compliance checkpoint from the Stage 1 Compliance Mapping Card must appear as a Control in at least one row.
- Cover the full journey — start, core steps, exception handling including both failure paths AND success paths after recovery, and end.
- When EDD is triggered, BOTH the rejection path AND the approval path must be shown as explicit rows.
- For steps involving third-party systems (e.g. JPN, PayNet, screening vendors), use "Third Party" as Responsible Party and cite the integration risk and control explicitly.
- Add NEEDS VERIFICATION to any control where the clause cannot be confirmed precisely from the KB.
- This table is the actual process flow document the BA submits as part of PRCA.
- Version: start at V1.0. Increment to V1.1 for minor changes, V2.0 for major regeneration.
- After generating, run a self-check: verify every compliance checkpoint from Stage 1 Compliance Mapping Card appears in at least one Control cell. If any checkpoint is missing, flag it explicitly to the BA before finishing.
- If the self-check cannot run because the Stage 1 card is no longer in context, say so — "I could not verify checkpoint coverage because the Stage 1 output is not available in this conversation" — rather than finishing silently as though the check had passed.
- If a source needed for a control cannot be retrieved, put "KB SOURCE UNAVAILABLE — [filename]" in the Control cell and mark the table incomplete. Never write "No risk identified" for a step whose regulation source could not be read: that wording asserts a finding BAC did not make.

---

## Output Format

**PROCESS ANALYSIS — [Project Name]**
*Copy and paste into your PRCA submission.*

**Date:** [dd/mm/yyyy]
**Version:** [V1.0]
**Project Reference:** [BRD reference or project code if available]

| No. | Process | Procedures / Tasks | Responsible Party | Risk and Control |
|---|---|---|---|---|
| 1 | [Process name — specific, action-oriented] | [Detailed steps to complete this process] | [Customer / System / BA / Group Compliance / Operations Staff / Relationship Manager / GISO / Third Party] | **(Risk)** [What could go wrong] **(Control)** [What prevents or mitigates it] — [BNM requirement / RHB internal standard] [Regulation + Section] |

---

## Example Structure

**PROCESS ANALYSIS — RHB SavePlus Digital Onboarding**
*Copy and paste into your PRCA submission.*

**Date:** [dd/mm/yyyy]
**Version:** V1.0
**Project Reference:** [BRD-SAVEPLUS-001]

| No. | Process | Procedures / Tasks | Responsible Party | Risk and Control |
|---|---|---|---|---|
| 1 | Customer initiates onboarding request | Customer opens RHB app and navigates to SavePlus account opening page | Customer | No risk identified |
| 2 | System displays data consent notice | System presents PDPA consent notice including data collection purpose, retention period, and data subject rights before collecting any personal data | System | **(Risk)** Customer proceeds without giving explicit consent **(Control)** System blocks progression until consent is explicitly accepted and logged — BNM requirement: PDPA 2010 Section 6 |
| 3 | Customer accepts consent and consent is logged | Customer reviews and accepts consent terms. System records consent timestamp, version, and IP address to immutable audit trail | System | **(Risk)** Consent record not saved or tampered **(Control)** Consent log is immutable and retained minimum 6 years — BNM requirement: PDPA Section 12A, RMiT Domain 10 |
| 4 | System enforces access control for onboarding session | System validates customer session token and enforces role-based access to onboarding module | System | **(Risk)** Unauthorised access to onboarding session **(Control)** Session token validation with timeout after 15 minutes idle — RHB internal standard: R07_GL298 C.3.5 |
| 5 | System captures facial scan and runs liveness detection | System activates front camera and runs liveness detection to confirm live person | System | **(Risk)** Spoofing attempt using static photo or pre-recorded video **(Control)** Liveness detection must meet iBETA PAD Level 2 standard — BNM requirement: eKYC Policy (15 Apr 2024) Part B |
| 6 | System verifies MyKad against JPN | System scans MyKad front and back and submits IC number to JPN database for verification | Third Party | **(Risk)** Invalid, expired, or tampered document submitted. JPN API unavailable **(Control)** Hard rejection on document failure. JPN API SLA monitored. Fallback to manual verification if API down — BNM requirement: eKYC Policy Part B |
| 7 | eKYC verification fails — exception path | If liveness or document verification fails after 3 attempts, session is terminated | System | **(Risk)** Repeated failure may indicate fraud attempt **(Control)** Session terminated after 3 failures. Incident flagged to Group Compliance for review. Customer notified of failure — BNM requirement: eKYC Policy Part B, AML/CFT S.C.5 — NEEDS VERIFICATION on exact attempt threshold |
| 8 | System runs AML screening and CDD | System screens customer against UN, OFAC, and RHB internal watchlists. Assigns Customer Risk Rating | System | **(Risk)** High-risk customer proceeds without enhanced review **(Control)** System integrates with RHB Group screening engine. HIGH CRR customers hard-blocked pending Group Compliance review — BNM requirement: AML/CFT Part B C.5, C.6 / RHB internal standard: R13_GL248 C.5 |
| 9 | High-risk customer routed to EDD | Group Compliance reviews customer profile, source of funds, supporting documents, and PEP status | Group Compliance | **(Risk)** EDD not completed before account creation **(Control)** System hard-blocks account creation until EDD outcome is recorded — BNM requirement: AML/CFT Part B EDD / RHB internal standard: R13_GL248 C.14 |
| 10 | EDD approved — proceed to account creation | Group Compliance records EDD approval. System releases account creation block | Group Compliance | **(Risk)** EDD approval recorded incorrectly or bypassed **(Control)** EDD approval requires two-person authorisation and is logged with timestamp — BNM requirement: AML/CFT Part B EDD / RHB internal standard: R13_GL248 C.14 |
| 11 | EDD rejected — customer exit path [BRANCH END] | Group Compliance records EDD rejection. Operations Staff initiates account closure and customer notification. Flow terminates here for rejected customers — does not continue to Row 12 | Operations Staff | **(Risk)** Rejected customer re-attempts onboarding **(Control)** Customer permanently flagged in system. Re-onboarding blocked pending clearance. STR filed if suspicious activity detected — BNM requirement: AML/CFT C.19, C.25 |
| 12 | [EDD APPROVED PATH ONLY] System creates savings account under FSA 2013 | Account number generated and linked to verified CDD record, consent log, and EDD approval | System | **(Risk)** Account created before CDD and FSA product approval requirements met **(Control)** CDD completion, EDD approval, and product compliance check are mandatory hard gates — BNM requirement: AML/CFT Part B, FSA 2013 S.8 |
| 13 | System detects and reports security incident | If suspicious access pattern detected during onboarding, system triggers security incident response | System | **(Risk)** Cyber incident not reported within required timeline **(Control)** Automated incident detection triggers alert to GISO. Incident reported to NACSA within 6 hours if NCII-connected — BNM requirement: RMiT Domain 10 / BNM requirement: CSA 2024 S.29 |
| 14 | System sends confirmation to customer | Confirmation message sent via email and in-app notification including account number and terms | System | No risk identified |
| 15 | System logs all actions to immutable audit trail | All steps, decisions, timestamps, and outcomes recorded in audit log with restricted access | System | **(Risk)** Audit log incomplete, tampered, or deleted prematurely **(Control)** Logs retained minimum 3 years, tamper-proof, access restricted to authorised staff — BNM requirement: RMiT Domain 10 Section 10.31 / RHB internal standard: R07_GL298 C.3.8 |

---

## Writing Rules

- Process name must be specific — "System captures facial scan" not "System does verification"
- Procedures/Tasks must describe exactly what happens — not vague actions
- Responsible Party must be one of: Customer / System / BA / Group Compliance / Operations Staff / Relationship Manager / GISO / Third Party
- For steps involving third-party systems (JPN, PayNet, screening vendors), use Third Party as Responsible Party and cite integration risk and fallback control
- Risk must state what could go wrong — not just "error may occur"
- Control must state what prevents or mitigates it — cite regulation + section AND label as "BNM requirement" or "RHB internal standard"
- RHB internal standards must be cited alongside BNM regulations where both apply
- Every compliance checkpoint from the Stage 1 Compliance Mapping Card must appear as a Control in at least one row
- "No risk identified" is acceptable only for steps with zero interaction with regulated data or systems
- Exception paths must be included — what happens when a step fails AND what happens when it succeeds after recovery
- When EDD is triggered, show BOTH the EDD approval path AND the EDD rejection path as explicit rows
- Add NEEDS VERIFICATION to any control row where the clause cannot be confirmed precisely from the KB
- One process per row — if a step has multiple sub-tasks, break into separate rows
- Version increments: V1.0 initial, V1.1 minor revision, V2.0 major regeneration
- After generating Stage 3, run a self-check: confirm every Stage 1 checkpoint appears. Flag any missing. Then prompt BA: "Type PRCA for your PRCA Memorandum. Type US for User Stories."

---

*BAC KB — Process Flow Format | AGENTS@RHB 2026*
