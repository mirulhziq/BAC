# PROJECT RISK AND COMPLIANCE ASSESSMENT (PRCA)
## RHB ComplianceHub — Demo Reference Template
**Purpose:** This is a sanitised reference template based on standard banking project compliance assessment frameworks. Use this to pre-assess project briefs before submission to Group Compliance.
**Note:** This template reflects standard industry practice for Malaysian licensed financial institutions under BNM regulatory requirements. Actual RHB PRCA form may differ — verify with Group Compliance before submission.

---

## SECTION 1 — PROJECT IDENTIFICATION

| Field | Required | What BA must provide |
|---|---|---|
| Project name | Mandatory | Full project name as registered in project management system |
| Project ID | Mandatory | System-generated project reference number |
| Project sponsor | Mandatory | Name and designation of business sponsor |
| BA name | Mandatory | Name of submitting Business Analyst |
| Submission date | Mandatory | Date of PRCA submission |
| Target go-live date | Mandatory | Planned production deployment date |
| Project type | Mandatory | New system / Enhancement / Decommission / Third-party integration |

**Common rejection reason:** Missing project ID or mismatched project name vs project management system.

---

## SECTION 2 — PROJECT SCOPE AND DESCRIPTION

| Field | Required | What BA must provide |
|---|---|---|
| Project objective | Mandatory | One paragraph — what the system does and why |
| Primary users | Mandatory | Internal staff / RHB customers / Third parties |
| Systems impacted | Mandatory | List all RHB systems this project touches or connects to |
| Data types involved | Mandatory | Customer personal data / Employee data / Financial data / No personal data |
| Estimated user volume | Mandatory | Number of users or transactions per day |
| Third-party involvement | Mandatory | Yes/No — if Yes, name the third party and nature of involvement |

**Common rejection reason:** "Systems impacted" left blank or too vague — e.g. "core banking" is not enough, must specify which module.

---

## SECTION 3 — REGULATORY AND COMPLIANCE MAPPING

| Field | Required | What BA must provide |
|---|---|---|
| Regulations triggered | Mandatory | List each regulation with section number and effective date |
| Regulation citations | Mandatory | Exact clause or paraphrase from each regulation |
| Risk profile | Mandatory | HIGH / MEDIUM / LOW with justification |
| Compliance obligations | Mandatory | What the system must do to comply with each regulation |
| Exemptions claimed | If applicable | Any regulations considered not applicable — with written justification |

**Common rejection reason:** Regulations listed without section numbers. Risk profile stated without justification. This is the most common reason PRCA bounces back.

---

## SECTION 4 — DATA CLASSIFICATION AND PRIVACY

| Field | Required | What BA must provide |
|---|---|---|
| Data classification | Mandatory | Public / Internal / Confidential / Restricted |
| Personal data involved | Mandatory | Yes/No — if Yes, specify type (name, IC, biometric, financial) |
| Biometric data | Mandatory | Yes/No — if Yes, PDPA Amendment 2024 Section 4 applies |
| Data residency | Mandatory | Where data is stored — Malaysia / Overseas / Cloud region |
| Retention period | Mandatory | How long data is kept and basis for retention period |
| Data breach notification plan | Mandatory if personal data | Documented plan to notify JPDP and affected users per PDPA Section 12A/12B |

**Common rejection reason:** Data classification marked "Internal" when customer data is involved — should be "Confidential" or "Restricted". Retention period not stated.

---

## SECTION 5 — PROCESS FLOW AND CONTROLS

| Field | Required | What BA must provide |
|---|---|---|
| Process flow diagram | Mandatory | Step-by-step flow with compliance checkpoints at each step |
| Compliance checkpoints | Mandatory | Each regulatory obligation mapped to the step where it applies |
| Control measures | Mandatory | What controls prevent compliance failure at each checkpoint |
| Exception handling | Mandatory | What happens when a compliance check fails — e.g. liveness check fails |
| Audit trail | Mandatory | How the system logs all actions for regulatory review |

**Common rejection reason:** Process flow submitted without compliance checkpoints. Flow shows happy path only — no exception handling documented.

---

## SECTION 6 — SECURITY AND TECHNOLOGY RISK

| Field | Required | What BA must provide |
|---|---|---|
| Authentication method | Mandatory | Password only / MFA / Biometric — must meet BNM RMiT Domain 10 |
| MFA implemented | Mandatory if customer-facing | Yes/No — if No, justification required |
| Penetration testing plan | Mandatory if internet-facing | When pen test will be conducted before go-live |
| Vulnerability assessment | Mandatory | Planned or completed — attach results if available |
| Incident response plan | Mandatory | Documented procedure referencing BNM RMiT Domain 10 |
| NCII classification | Mandatory | Is this system NCII or connected to NCII? Yes/No |

**Common rejection reason:** MFA not planned for customer-facing system. No incident response plan attached.

---

## SECTION 7 — THIRD-PARTY AND OUTSOURCING RISK

| Field | Required | If third party involved |
|---|---|---|
| Third-party name | Mandatory | Full legal name of vendor or partner |
| Nature of involvement | Mandatory | Data processor / API provider / SaaS / Outsourced function |
| Due diligence completed | Mandatory | Yes/No — attach evidence if Yes |
| Contractual security obligations | Mandatory | Confirm data security clauses in contract per BNM RMiT Part B |
| Data shared with third party | Mandatory | What customer or internal data is shared — PDPA and Open Finance obligations |
| BNM prior approval required | If material outsourcing | FSA 2013 Section 106 — material outsourcing requires BNM prior written approval |

**Common rejection reason:** Third party named but no due diligence evidence attached. Data shared not specified.

---

## SECTION 8 — APPROVALS AND SIGN-OFF TRAIL

| Approver | Role | Required when |
|---|---|---|
| Project BA | Submitter | All projects — signs off completeness of submission |
| Project Manager | Reviewer | All projects — confirms scope accuracy |
| GISO (Group Information Security Officer) | Security reviewer | Projects involving customer data, NCII, or biometric |
| Group Compliance | Compliance gate | All projects — mandatory before BRD sign-off |
| Group Legal | Legal reviewer | Projects involving new regulations, third-party contracts, or data sharing |
| Group Data Office | Data reviewer | Projects involving personal data or data residency changes |
| BNM prior approval | Regulator | Material outsourcing (FSA 2013 S.106), new eKYC implementation (BNM eKYC Part C) |

**Common rejection reason:** Submitted directly to Group Compliance without GISO sign-off first. Missing Group Data Office sign-off when personal data is involved.

---

## PRCA READINESS SCORING

When agent runs PRCA pre-assessment, score each section:

| Status | Meaning |
|---|---|
| ✅ Ready | All required fields present and complete |
| ⚠️ Partial | Some fields present but incomplete or missing detail |
| ❌ Missing | Required field not addressed in brief at all |
| 🔍 Needs verification | Cannot confirm from brief — BA must check |

**Submission rule:** All Section 3 (Regulatory Mapping) and Section 8 (Sign-off Trail) items must be ✅ Ready before submission. Any ❌ Missing in these sections = guaranteed rejection.

---
*RHB ComplianceHub KB — PRCA Demo Reference Template | AGENTS@RHB 2026*
*Based on standard Malaysian banking compliance assessment frameworks. Not the actual RHB PRCA form.*
---

## PRCA READINESS SCORECARD FORMAT

When agent runs PRCA command, output this exact format:

**PRCA READINESS SCORECARD — [Project Name]**

| Section | Status | Detail | Action Needed |
|---|---|---|---|
| 1 — Project Identification | ✅/⚠️/❌ | [What is present or missing from the brief] | [What BA must do] |
| 2 — Scope and Description | ✅/⚠️/❌ | [What is present or missing] | [What BA must do] |
| 3 — Regulatory Mapping | ✅/⚠️/❌ | [What is present or missing] | [What BA must do] |
| 4 — Data Classification | ✅/⚠️/❌ | [What is present or missing] | [What BA must do] |
| 5 — Process Flow | ✅/⚠️/❌ | [Generated via PF command / Not yet generated] | [Type PF to generate] |
| 6 — Security and Technology Risk | ✅/⚠️/❌ | [What is present or missing] | [What BA must do] |
| 7 — Third-Party Risk | ✅/⚠️/❌ | [What is present or missing] | [What BA must do] |
| 8 — Approvals and Sign-off Trail | ✅/⚠️/❌ | [What is present or missing] | [What BA must do] |

**🔴 TOP REJECTION RISKS**

| Risk | Why it gets rejected | Fix before submitting |
|---|---|---|
| [Most likely rejection reason for this project] | [Why reviewers reject this] | [Specific action] |
| [Second rejection risk] | [Why] | [Fix] |
| [Third rejection risk] | [Why] | [Fix] |

**Overall readiness:** [READY TO SUBMIT / NOT READY — X sections need attention]

> ⚠️ Based on standard Malaysian banking compliance frameworks. Verify all items against the actual RHB PRCA form with Group Compliance before submission.

