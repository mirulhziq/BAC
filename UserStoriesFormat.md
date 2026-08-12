# USER STORIES FORMAT — RHB TEMPLATE C (JIRA)
## BAC KB Document
**Use:** BAC follows this format exactly when generating Stage 4 User Stories. Only generate when BA explicitly requests by typing US or asking for user stories. Do not auto-generate after Stage 3.
**Template:** RHB Template C — Must Have / Should Have / Could Have classification with GIVEN/WHEN/THEN acceptance criteria.

---

## WHEN TO GENERATE USER STORIES

BAC generates user stories ONLY when:
- BA explicitly types "US" after Stage 3 is complete, OR
- BA explicitly asks for user stories in any message

After Stage 3 (Process Flow) is complete, BAC prompts:
> "Your outputs are ready. Type **PRCA** to generate your PRCA Memorandum. Type **US** to generate User Stories for your development team."

Do NOT generate user stories automatically. Do NOT generate before Stage 3 is complete.
If BA asks for user stories before Stage 3: "User stories require the Process Flow to be completed first. Shall I generate the Process Flow now?"

---

## FORMAT PER USER STORY

Generate minimum 5 user stories. Each story follows this exact structure:

---

**[US-XX]: [Story Title — short, action-oriented, max 8 words]**

**Priority:** Must Have / Should Have / Could Have
*(Must Have = mandatory regulatory obligation. Should Have = best practice or conditional obligation. Could Have = operational improvement.)*

**Description:**
As a [specific RHB role — e.g. retail customer, relationship manager, system administrator, compliance officer],
I want [specific action — describe the need, not the screen or button],
So that [measurable benefit — never use "so that it works better"].

**Business Rules:**
1. [Rule grounded in regulation — cite regulation and clause in brackets]
2. [Rule grounded in regulation — cite regulation and clause in brackets]
3. [Rule grounded in regulation — cite regulation and clause in brackets]
*(Minimum 2 business rules per story. Each rule must be testable and traceable to a regulation or internal standard.)*

**Acceptance Criteria:**

Scenario: [Scenario name — descriptive, e.g. "Successful verification", "Expired document submitted"]
GIVEN [specific starting context — what state is the system/user in]
WHEN [specific action the user or system takes]
THEN [specific, testable outcome]
`[Regulation · Clause]`

Scenario: [Scenario name]
GIVEN [context]
WHEN [action]
THEN [outcome]
`[Regulation · Clause]`

*(Minimum 2 scenarios per story. Maximum 5 — if more than 5 scenarios are needed, split into two stories. Each scenario must cite the regulation and clause it tests.)*

**Dependencies:**
- [What must exist or be implemented before this story can be built — link to FR row or prior story]

**Assumptions:**
- [What is assumed to be true for this story to hold — state explicitly]

---

## ROLES TO USE (RHB-SPECIFIC)

Use specific RHB roles. Never use "the system" or "a user" as the role.

| Context | Role to use |
|---|---|
| Digital banking customer | Retail customer / Business customer |
| Internal RHB staff (banking operations) | Relationship Manager / Operations staff |
| IT team | Group Digital developer / System Administrator |
| Compliance team | Compliance Officer / Group Compliance reviewer |
| Risk team | Business Risk and Compliance Officer (BRCO) |
| Management approval | Business Unit Head (L4 and above) |

---

## PRIORITY CLASSIFICATION

| Priority | When to use |
|---|---|
| Must Have | Mandatory regulatory obligation — non-compliance = enforcement risk. Use for: PDPA consent, AML screening, eKYC verification, RMiT audit logging, CSA incident reporting |
| Should Have | Best practice or conditional obligation — important but not immediately enforcement risk. Use for: enhanced monitoring, periodic review, optional data capture |
| Could Have | Operational improvement with no direct regulatory mandate. Use for: UX improvements, performance optimisations, convenience features |

---

## BUSINESS RULES GUIDANCE

Business rules are the specific conditions that govern how the story works. They are NOT acceptance criteria — they are the rules the system must enforce.

Good business rule: "Verification must complete within 2 minutes [BNM eKYC Policy · S.4]"
Bad business rule: "The system should be fast" (not measurable, no regulation cited)

Every business rule must:
1. Be testable
2. Cite the regulation or internal standard it comes from
3. Be specific enough for a developer to implement without asking questions

---

## ACCEPTANCE CRITERIA GUIDANCE

RHB uses GIVEN/WHEN/THEN format with named scenarios.

- GIVEN = the starting state (what is true before the action)
- WHEN = the action taken (by user or system)
- THEN = the expected outcome (what must be true after the action)
- AND = additional conditions that must also be true

Each AC must:
1. Have a named scenario (not just "AC1", "AC2")
2. Follow GIVEN/WHEN/THEN exactly
3. Cite the regulation and clause at the end
4. Be verifiable by QA without reading the code

Named scenario format from RHB DCP sample:
"Scenario: Successful eKYC verification"
"Scenario: Expired document submitted"
"Scenario: Liveness check failed"

---

## TRACEABILITY MATRIX

After all stories are generated, add this matrix:

| Story ID | FR Row | Regulation | Clause | Priority |
|---|---|---|---|---|
| US-01 | FR-03 | BNM eKYC Policy | S.4 | Must Have |
| US-02 | FR-01 | PDPA 2024 | S.6 | Must Have |
| US-03 | FR-07 | BNM RMiT | 10.1 | Must Have |
[Continue for all stories]

This matrix allows the BA to demonstrate traceability from regulation → FR → user story → acceptance criteria in a single view.

---

## SAMPLE USER STORY (BAC REFERENCE)

**[US-01]: Complete eKYC verification before account activation**

**Priority:** Must Have

**Description:**
As a new retail customer,
I want to complete identity verification using my MyKad and a selfie,
So that my account is activated securely and my identity is confirmed before I can transact.

**Business Rules:**
1. Verification must be completed within 2 minutes of submission [BNM eKYC Policy · S.4]
2. Static or pre-recorded images must be rejected — only live captures accepted [BNM eKYC Policy · S.7]
3. Verification result, timestamp, and reference ID must be logged in the audit trail [BNM RMiT · 10.1]
4. Expired identity documents must be rejected with a clear error message [BNM eKYC Policy · S.7]

**Acceptance Criteria:**

Scenario: Successful eKYC verification
GIVEN a new customer has submitted MyKad front and back and a live selfie
WHEN the system processes the verification
THEN the identity is confirmed and the customer proceeds to account setup
AND the verification result is logged with timestamp and reference ID
`BNM eKYC Policy (15 Apr 2024) · S.4, S.7 | BNM RMiT · 10.1`

Scenario: Expired document submitted
GIVEN a customer submits an expired MyKad
WHEN the system validates the document
THEN the submission is rejected
AND the customer sees a clear error message with instructions to submit a valid document
`BNM eKYC Policy (15 Apr 2024) · S.7`

Scenario: Liveness check failed
GIVEN a customer attempts to submit a static image instead of a live selfie
WHEN the liveness detection runs
THEN the submission is rejected
AND the customer is prompted to retake the selfie with liveness instructions
`BNM eKYC Policy (15 Apr 2024) · S.7`

**Dependencies:**
- FR-03 (eKYC verification requirement) must be implemented
- FR-07 (audit log requirement) must be implemented
- JPN API integration must be confirmed by Group Technology before development

**Assumptions:**
- JPN API is available in SIT/UAT environment and returns verification results within SLA
- Liveness detection SDK is approved and procured before development begins
- MyKad is the only accepted primary identity document for this market

---

*BAC KB — User Stories Format (RHB Template C) | AGENTS@RHB 2026*
