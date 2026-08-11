# BRD OUTPUT FORMATS
## RHB ComplianceHub — KB Document
**Use:** Agent refers to this document when generating FR, NFR, OV, or ALL sections in Stage 2.

---

## FR — Functional Requirements

Rules:
- Minimum 8 rows. Generate more if the project warrants it.
- Every requirement uses "shall" only. Never "should", "may", or "could".
- Each row tied to a triggered regulation gets full citation details.
- Rows with no compliance obligation get "No obligation — GROUNDED" and dashes for regulation fields.

**FUNCTIONAL REQUIREMENTS — [Project Name]**
*Copy and paste into your BRD.*

| ID | Requirement | Compliance Obligation | Regulation | Section | Date |
|---|---|---|---|---|---|
| FR-001 | The system shall [specific, testable statement]. | [What BA must document] | [Regulation] | [X.X] | [Date] |
| FR-002 | The system shall [specific, testable statement]. | [What BA must document] | [Regulation] | [X.X] | [Date] |
| FR-003 | The system shall [specific, testable statement]. | No obligation — GROUNDED | — | — | — |
| FR-004 | The system shall [specific, testable statement]. | [What BA must document] | [Regulation] | [X.X] | [Date] |
| FR-005 | The system shall [specific, testable statement]. | No obligation — GROUNDED | — | — | — |
| FR-006 | The system shall [specific, testable statement]. | [What BA must document] | [Regulation] | [X.X] | [Date] |
| FR-007 | The system shall [specific, testable statement]. | No obligation — GROUNDED | — | — | — |
| FR-008 | The system shall [specific, testable statement]. | [What BA must document] | [Regulation] | [X.X] | [Date] |

---

## NFR — Non-Functional Requirements

Rules:
- Minimum 5 rows. Must cover all 5 categories: Security, Availability, Performance, Auditability, Data Residency.
- Every requirement uses "shall" only.
- Requirements must be measurable — include specific metrics where possible (e.g. 99.9% uptime, AES-256 encryption).

**NON-FUNCTIONAL REQUIREMENTS — [Project Name]**
*Copy and paste into your BRD.*

| ID | Category | Requirement | Compliance Obligation | Regulation | Section | Date |
|---|---|---|---|---|---|---|
| NFR-001 | SECURITY | The system shall [measurable security statement]. | [What BA must document] | [Regulation] | [X.X] | [Date] |
| NFR-002 | AVAILABILITY | The system shall [measurable availability statement, e.g. 99.9% uptime]. | No obligation — GROUNDED | — | — | — |
| NFR-003 | PERFORMANCE | The system shall [measurable performance statement, e.g. response < 3s]. | No obligation — GROUNDED | — | — | — |
| NFR-004 | AUDITABILITY | The system shall [measurable audit statement, e.g. retain logs 3 years]. | [What BA must document] | [Regulation] | [X.X] | [Date] |
| NFR-005 | DATA RESIDENCY | The system shall [measurable data residency statement]. | [What BA must document] | [Regulation] | [X.X] | [Date] |

---

## OV — Project Overview

Rules:
- Overview Paragraph: max 5 sentences covering what it does, who uses it, problem solved, RHB connection.
- Change Gate row is mandatory for all projects.

**PROJECT OVERVIEW — [Project Name]**
*Copy and paste into your BRD.*

| Field | Details |
|---|---|
| Project Name | [Name] |
| Objective | [What the system does — one sentence] |
| Primary Users | [Who uses it] |
| Problem Solved | [What problem it addresses] |
| RHB Integration | [How it connects to RHB infrastructure] |
| Change Gate | Group Compliance sign-off required before BRD approval per RHB Change Management Policy |

**Overview Paragraph:** [One paragraph, max 5 sentences: what it does, who uses it, what problem it solves, how it connects to RHB infrastructure.]

---

## ALL — Full BRD Output Sequence

When BA types ALL, output in this exact order:
1. OV (Project Overview)
2. FR (Functional Requirements)
3. NFR (Non-Functional Requirements)

Add a divider between each section.

---

## Iteration Rules

When BA requests changes to a previously generated section (e.g. "add 3 more FRs", "update NFR-003"):
- Regenerate only the affected section with the change applied.
- Keep all other sections and the Compliance Mapping Card unchanged.
- Number new rows continuing from the last ID (e.g. FR-009, FR-010, FR-011).

---
*RHB ComplianceHub KB — BRD Output Formats | AGENTS@RHB 2026*
