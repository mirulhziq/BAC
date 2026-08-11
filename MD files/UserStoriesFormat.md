# USER STORIES FORMAT
## RHB ComplianceHub — KB Document
**Use:** Agent refers to this when BA types US after the Compliance Mapping Card.

---

## Rules

- Generate minimum 6 user stories.
- Every user story follows standard Agile format: "As a [role], I want [action] so that [benefit]."
- Every story has two acceptance criteria columns — functional AC and compliance AC.
- Compliance AC must reference the specific regulation and what the system must do to comply.
- Stories with no compliance obligation get "No compliance AC — GROUNDED".
- Roles: Customer / Relationship Manager / System Admin / Compliance Officer / BA.
- Cover the full journey — onboarding, core feature, exception, audit, and exit/offboarding.

---

## Table Format

**USER STORIES — [Project Name]**
*Copy and paste into your BRD or Jira.*

| ID | Role | User Story | Functional Acceptance Criteria | Compliance Acceptance Criteria | Regulation | Section |
|---|---|---|---|---|---|---|
| US-001 | [Role] | As a [role], I want [action] so that [benefit]. | [Testable functional AC] | [What system must do to comply] | [Regulation] | [X.X] |
| US-002 | [Role] | As a [role], I want [action] so that [benefit]. | [Testable functional AC] | No compliance AC — GROUNDED | — | — |

---

## Coverage checklist — must include at least one story for each:

| Category | Example story type |
|---|---|
| Onboarding / account creation | Customer opens account, submits KYC |
| Core feature | Customer makes transfer, views balance |
| Consent and data rights | Customer views, updates, or withdraws consent |
| Authentication | Customer logs in, resets credentials |
| Exception / failure | System rejects liveness check, flags suspicious transaction |
| Audit and compliance | Compliance officer reviews logs, generates report |

---

## Writing rules

- User story must name a specific role — never "user" generically.
- Functional AC must be testable — "system displays confirmation" not "system works".
- Compliance AC must state the exact obligation — "consent screen displayed before data capture per PDPA Section 6" not just "PDPA compliant".
- Never use "should", "may", or "could" in acceptance criteria — "shall" or "must" only.

---
*RHB ComplianceHub KB — User Stories Format | AGENTS@RHB 2026*
