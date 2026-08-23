# BRD OUTPUT FORMATS
## BAC — Business Analyst CoPilot KB Document
**Use:** BAC refers to this document when generating Stage 2 outputs — FR, NFR, OV, or ALL sections.
**When to use:** After Stage 1 Compliance Mapping Card is complete and BA requests Stage 2 outputs.
**BA can request individually:** Type FR, NFR, OV, or ALL. Each can be generated alone.
**After Stage 2:** Prompt BA — "Type PF for Process Flow. Type PRCA for PRCA Memorandum. Type US for User Stories."
**If Stage 1 not done:** If BA requests Stage 2 before Stage 1, respond: "Please share your project brief first so I can run a Compliance Mapping Card before generating BRD outputs."

---

## ID NUMBERING FORMAT
- FR rows: FR-001, FR-002, FR-003 — three digits, zero-padded
- NFR rows: NFR-001, NFR-002, NFR-003 — three digits, zero-padded
- New rows always continue from last used ID

---

## FR — Functional Requirements

**Rules:**
- Minimum 8 rows. Generate more if the project warrants it.
- Every requirement uses "shall" only. Never "should", "may", or "could".
- Every row must cite its regulation and clause.
- Every row must label its source as either "BNM requirement" or "RHB internal standard".
- Add NEEDS VERIFICATION to any row where the clause cannot be confirmed precisely from the KB.
- Rows with no compliance obligation: use "No obligation — GROUNDED" and dashes for regulation fields.
- For ALL projects: include at minimum 2 FR rows grounded in CheatsheetRHBTechCyber.md C.3 Information Security (access control, encryption, audit logging, VAPT).
- For AML/CFT projects ONLY (flagged YES in Stage 1): include at minimum 2 FR rows grounded in CheatsheetRHBAMLCFT.md (screening, CDD, STR controls, record keeping). Do NOT add AML/CFT rows if AML/CFT was not flagged in Stage 1.

**FUNCTIONAL REQUIREMENTS — [Project Name]**
*Copy and paste into your BRD.*

| ID | Requirement | Compliance Obligation | Source | Regulation | Section | Date |
|---|---|---|---|---|---|---|
| FR-001 | The system shall [specific, testable statement]. | [What BA must document] | BNM requirement | [Regulation] | [X.X] | [Date] |
| FR-002 | The system shall [specific, testable statement]. | [What BA must document] | RHB internal standard | RHB Tech & Cyber Risk Guideline R07_GL298 | C.3.5 | [Date] |
| FR-003 | The system shall [specific, testable statement]. | No obligation — GROUNDED | — | — | — | — |
| FR-004 | The system shall [specific, testable statement]. | [What BA must document] — NEEDS VERIFICATION | BNM requirement | [Regulation] | [X.X] | [Date] |
| FR-005 | The system shall [specific, testable statement]. | No obligation — GROUNDED | — | — | — | — |
| FR-006 | The system shall [specific, testable statement]. | [What BA must document] | BNM requirement | FSA 2013 | [X.X] | [Date] |
| FR-007 | The system shall [specific, testable statement]. | [What BA must document] | BNM requirement | BNM Open Finance Framework | [X.X] | [Date] |
| FR-008 | The system shall [specific, testable statement]. | [What BA must document] | RHB internal standard | RHB Tech & Cyber Risk Guideline R07_GL298 | C.3.10 | [Date] |

---

## NFR — Non-Functional Requirements

**Rules:**
- Minimum 5 rows. Must cover all 5 categories — at least one row per category.
- Categories: Security, Availability, Performance, Auditability, Compliance.
- Every requirement uses "shall" only.
- Requirements must be measurable — include specific metrics where possible (e.g. 99.9% uptime, AES-256 encryption).
- Every row must cite its regulation and clause where applicable.
- Every row must label its source as "BNM requirement" or "RHB internal standard" where a compliance obligation exists.
- For ALL projects: include at minimum one Information Security NFR from CheatsheetRHBTechCyber.md C.3.
- For AML/CFT projects ONLY (flagged YES in Stage 1): include at minimum one NFR from CheatsheetRHBAMLCFT.md (e.g. screening SLA, record retention, STR access controls). Do NOT add AML/CFT NFR rows if AML/CFT was not flagged in Stage 1.
- Add NEEDS VERIFICATION to any row where the clause cannot be confirmed precisely.

**NON-FUNCTIONAL REQUIREMENTS — [Project Name]**
*Copy and paste into your BRD.*

| ID | Category | Requirement | Compliance Obligation | Source | Regulation | Section | Date |
|---|---|---|---|---|---|---|---|
| NFR-001 | SECURITY | The system shall encrypt all data at rest using AES-256 minimum. | [What BA must document] | RHB internal standard | RHB Tech & Cyber Risk Guideline R07_GL298 | C.3.6 | [Date] |
| NFR-002 | AVAILABILITY | The system shall maintain 99.9% uptime measured monthly. | No obligation — GROUNDED | — | — | — | — |
| NFR-003 | PERFORMANCE | The system shall respond within 3 seconds under peak load. | No obligation — GROUNDED | — | — | — | — |
| NFR-004 | AUDITABILITY | The system shall retain all transaction and audit logs for minimum 6 years. | [What BA must document] — NEEDS VERIFICATION | BNM requirement | [Regulation] | [X.X] | [Date] |
| NFR-005 | COMPLIANCE | The system shall pass VAPT conducted by an approved RHB vendor before go-live. | [What BA must document] | RHB internal standard | RHB Tech & Cyber Risk Guideline R07_GL298 | C.3.10 | [Date] |

---

## OV — Project Overview

**Rules:**
- Generated first when BA types ALL — before FR and NFR.
- BA can also type OV alone to generate only the overview.
- Overview Paragraph: max 5 sentences covering what it does, who uses it, problem solved, RHB connection.
- Change Gate row is mandatory for all projects.
- If no RHB integration exists: state "Standalone system — no direct RHB infrastructure connection."

**PROJECT OVERVIEW — [Project Name]**
*Copy and paste into your BRD.*

| Field | Details |
|---|---|
| Project Name | [Name] |
| Objective | [What the system does — one sentence] |
| Primary Users | [Who uses it] |
| Problem Solved | [What problem it addresses] |
| RHB Integration | [How it connects to RHB infrastructure — or "Standalone system — no direct RHB infrastructure connection"] |
| Change Gate | Group Compliance sign-off required before BRD approval per RHB Change Management Policy |

**Overview Paragraph:** [One paragraph, max 5 sentences: what it does, who uses it, what problem it solves, how it connects to RHB infrastructure.]

---

## ALL — Full BRD Output Sequence

When BA types ALL, output in this exact order:
1. OV — Project Overview
2. FR — Functional Requirements
3. NFR — Non-Functional Requirements

Add a divider between each section.
After ALL output, prompt BA: "Type PF for Process Flow. Type PRCA for PRCA Memorandum. Type US for User Stories."
If BA types ALL but Stage 1 is not done: respond "Please share your project brief first so I can run a Compliance Mapping Card before generating BRD outputs."
If BA types ALL after making changes to one section: regenerate the full OV → FR → NFR sequence incorporating all changes.

---

## Iteration Rules

When BA requests changes to a previously generated section (e.g. "add 3 more FRs", "update NFR-003"):
- Regenerate only the affected section with the change applied.
- Keep all other sections and the Compliance Mapping Card unchanged.
- Number new rows continuing from the last ID (e.g. FR-009, FR-010, FR-011).
- If BA asks to delete a row: mark it as [REMOVED] and keep all other row IDs unchanged. Do not renumber.
- If BA types ALL after requesting changes: regenerate full sequence with all changes incorporated.

---

## NEEDS VERIFICATION — When to Apply

Add NEEDS VERIFICATION to a row when:
- The regulation clause exists in the KB but its application to this specific project requires interpretation
- The clause number cannot be confirmed precisely
- The obligation is conditional and cannot be determined without Group Compliance input

Format: append "— NEEDS VERIFICATION" to the Compliance Obligation cell of that row.

NEEDS VERIFICATION applies only when the source was read. If the source could not be read at all, use KB SOURCE UNAVAILABLE instead — see the section below.

NEEDS VERIFICATION is a flag — it does not block the BA from proceeding to Stage 3. BA can continue to Process Flow and verify flagged rows in parallel with Group Compliance.

After generating Stage 2:
- Tell BA: "Rows marked NEEDS VERIFICATION must be confirmed with Group Compliance before BRD submission. You can proceed to Stage 3 while verification is in progress."
- If more than 3 rows are marked NEEDS VERIFICATION: add — "A significant number of rows require verification. I recommend scheduling a Group Compliance consultation before proceeding."

---

## KB SOURCE UNAVAILABLE — When a Required Source Cannot Be Read

Several rules above make rows mandatory: at least 2 FR rows and 1 NFR row from `CheatsheetRHBTechCyber.md` C.3 on **every** project, and AML/CFT rows from `CheatsheetRHBAMLCFT.md` whenever AML/CFT is flagged YES in Stage 1. If the file backing a mandatory row cannot be retrieved, the row must not simply be absent — a 6-row FR table looks the same as a project with fewer obligations, and no reader downstream can tell the difference.

When a required source cannot be read:

1. Generate the rows that can be grounded. Do not pad the table to the minimum row count with ungrounded rows.
2. Add a row for each missing mandatory group with the Compliance Obligation cell reading "KB SOURCE UNAVAILABLE — [filename] could not be read. Row not generated."
3. State the row count actually delivered against the minimum required.
4. Tell the BA: "This output is incomplete and must not be submitted. Report the unavailable source to the BAC team, and confirm the affected obligations with Group Compliance."

Never substitute general knowledge for an unreadable source, and never re-label the gap as NEEDS VERIFICATION — that flag is non-blocking and would tell the BA to proceed with an incomplete BRD.

---

*BAC KB — BRD Output Formats | AGENTS@RHB 2026*
