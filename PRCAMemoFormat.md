# PRCA MEMORANDUM — PRE-FILL FORMAT
## BAC KB Document
**Reference:** FGRIS 004/2017_v3 (Updated 22.08.2024) — RHB Banking Group Memorandum Template for PRCA
**Use:** BAC uses this file to generate a pre-filled PRCA Memorandum draft when BA types PRCA after Stage 3 is complete.
**Output:** BAC fills Sections 1–5 and 8 from the project brief and prior outputs. Sections 6, 7, 9, 10 have placeholders for BA to complete. Section 11 is always a placeholder — requires physical/DocuSign signature.
**Missing prerequisite:** Sections 4 and 5 come from Stage 1 and Section 8 comes from Stage 3. If either stage is absent from the conversation, do not emit the memo with those sections blank — a blank regulatory section in a PRCA submission reads as "no regulatory requirements". Respond: "The PRCA Memorandum needs [Stage 1 Compliance Mapping / Stage 3 Process Flow] first. Shall I generate that now?" and generate the memo only once the prerequisite exists.
**Unavailable source:** If a source needed for Section 5 or the residual risk rating cannot be retrieved, write "KB SOURCE UNAVAILABLE — [filename] could not be read" in that section, mark the memo incomplete, and tell the BA not to submit it. Never leave the gap unmarked and never downgrade it to NEEDS VERIFICATION, which is non-blocking.

---

## HOW BAC GENERATES THE PRCA MEMO

### What BAC fills automatically (from prior conversation context):
- Section 1 (Purpose) — from project name and scope
- Section 2 (Background) — from the project brief
- Section 3 (Stakeholders) — from user types identified in the brief
- Section 4 (Justification) — from the compliance mapping card (Stage 1)
- Section 5 (Regulatory Requirements) — from Stage 1 regulations triggered, with BNM/RHB document references
- Section 8 (Operating Process Structure) — from Stage 3 Process Flow output

### What BA must complete manually (BAC provides placeholder + guidance):
- Section 6 (System Requirement) — BA confirms systems involved and enhancement scope
- Section 7 (Accounting Treatment) — BA consults Group Finance
- Section 9 (Challenges) — BA identifies operational risks and constraints
- Section 10 (Operational Readiness) — BA completes status for each area
- Section 11 (Sign Off) — Requires L4+ physical/DocuSign signature

---

## PRCA MEMORANDUM TEMPLATE — BAC OUTPUT FORMAT

---

**MEMORANDUM**
**RHB BANKING GROUP**
FGRIS 004/2017_v3 (Updated on 22.08.2024)

---

**To:** [Name — at least L4 level of process owner]
[Name — Head, Group Non-Financial Risk Management]
[Entity Chief Risk Officer / Head, Regional Risk / Group Chief Risk Officer]

**From:** [Name — Head of submitting department]

**Date:** [To be inserted upon review completion — dd/mm/yyyy]

**Subject:** PRCA for [BAC inserts: specific process title from project brief]

---

| Field | Value |
|---|---|
| **PRCA type** | [BAC inserts: New process / Revision of existing process — based on brief context] |
| **Residual risk rating** | [BAC inserts: expected rating based on regulations triggered — see CheatsheetRHBPRCA.md C.2. Flag as Undetermined if insufficient data] |
| **Process ownership** | [BAC inserts: Within Group Digital / Cross-function — based on stakeholders identified] |

---

### 1. PURPOSE

The purpose of this memo is to seek endorsement for the assessment and approval for implementation of the proposed process: **[BAC inserts: project name and primary function from brief]**.

[BAC inserts 2–3 sentences describing the compliance context — which regulations apply and why this process requires PRCA.]

---

### 2. BACKGROUND

[BAC generates from project brief — includes:]
- Summary of the project and what is being built or changed
- Business driver for the project
- Comparison with existing process (if revision) or statement that this is a new process
- Relevant approvals already obtained (BAC flags: "Insert any GMC/GTAC approvals obtained for this initiative")

---

### 3. STAKEHOLDERS / AFFECTED PARTIES

The proposed process is applicable to the following stakeholders and affected parties, who have been engaged on the [new process / revision]:

[BAC inserts: list of user types and internal teams identified from the project brief and Stage 3 Process Flow — e.g. retail customers, Group Digital development team, Group Compliance, Operations]

[TO BE CONFIRMED BY BA — Add any additional stakeholders not identified above]

---

### 4. JUSTIFICATION

[BAC generates justification based on compliance mapping:]

The implementation of this process is required for the following reasons:

1. **Regulatory compliance:** [BAC inserts: regulations triggered and the specific obligation they impose — drawn from Stage 1 Compliance Mapping Card]
2. **Business enablement:** [BAC inserts: business benefit from project brief — e.g. enabling digital onboarding, improving transaction processing]
3. **Risk management:** [BAC inserts: how the process improves or manages risk compared to current state]

---

### 5. RELATED REGULATORY / INTERNAL GOVERNANCE REQUIREMENTS

The proposed process is implicated by the following:

| No. | Title | Type | Summary of scope |
|---|---|---|---|
[BAC generates one row per triggered regulation — format below:]
| 1 | [Regulation name — e.g. BNM AML/CFT/CPF Policy (5 Feb 2024)] | [New / Change] | [Brief summary of what the regulation requires for this specific process — cite specific section where possible] |
| 2 | [Regulation name] | [New / Change] | [Summary] |
[Continue for all triggered regulations from Stage 1]

In addition, the proposed process adheres to the following RHB internal governance requirements:

| No. | Title | Summary |
|---|---|---|
| 1 | RHB Group AML/CFT/CPF Guidelines (R13_GL248) | [BAC inserts if AML/CFT triggered — key internal obligations applicable to this process] |
| 2 | RHB Technology & Cyber Risk Management Guideline (R07_GL298) | Applies to all Group Digital systems — information security, access control, encryption, audit logging requirements |
| 3 | RHB Internal Standards | All Group Digital projects — as per RHB Group Digital governance framework |

**NEEDS VERIFICATION:** BA to confirm with Group Compliance whether any additional internal policies apply to this specific process.

---

### 6. SYSTEM REQUIREMENT

[PLACEHOLDER — TO BE COMPLETED BY BA]

Guidance: Describe the systems involved in the proposed process. For each system state:
- System name
- Whether it requires enhancement or is newly implemented
- Expected go-live date
- Owner (Group Digital team / vendor)

---

### 7. ACCOUNTING TREATMENT

[PLACEHOLDER — TO BE COMPLETED BY GROUP FINANCE]

Guidance: State any change or impact to accounting treatment or journal entries resulting from this process. If no accounting impact, state: "No accounting treatment changes are required for this process."

---

### 8. OPERATING PROCESS STRUCTURE / ARRANGEMENT

The proposed process operates as follows:

**End-to-end process summary:**
[BAC generates from Stage 3 Process Flow — narrative summary of how the process flows from initiation to completion]

**Process steps with compliance controls:**

[BAC inserts the Stage 3 Process Flow table directly here:]

| Step | Actor | Action | Compliance Checkpoint | Regulation |
|---|---|---|---|---|
[Copied from Stage 3 output]

**List of processes involved:**
[BAC generates from Stage 3 — bulleted list of each major process step with one-sentence summary]

**Control measures:**
[BAC summarises the compliance checkpoints identified in Stage 3 and cross-references to FR/NFR from Stage 2]

---

### 9. CHALLENGES

[PLACEHOLDER — TO BE COMPLETED BY BA]

Guidance: Document any challenges or constraints that could affect effective process implementation. Include:
- Operational risks not covered in the process map
- Controls being removed without replacement (must be flagged with justification)
- Dependencies on other teams or systems not yet confirmed
- Timeline risks
- Recommended solutions for each challenge identified

If no challenges: state "No material challenges identified at this stage. BA to update before final submission."

---

### 10. OPERATIONAL READINESS

Operational readiness consideration has been made for the implementation of the proposed process:

| Area | Status | Details |
|---|---|---|
| Prior consultation | [N/A / Completed / Outstanding] | [BA to insert: engagement scope with each stakeholder] |
| Relevant initiative's approval(s) | [N/A / Completed / Outstanding] | [BA to insert: GMC, GTAC, or other approvals] |
| Related regulatory/internal governance requirements | [N/A / Completed / Outstanding] | [BA to confirm: any outstanding items from Section 5] |
| System readiness | [N/A / Completed / Outstanding] | [BA to insert: date or expected date of system implementation] |
| Documentation | [N/A / Completed / Outstanding] | [BA to insert: Operation Manual, system manual — expected publication date] |
| Accounting treatment | [N/A / Completed / Outstanding] | [BA to insert: date or expected completion of accounting entries review] |
| Communication | [N/A / Completed / Outstanding] | [BA to insert: intended communication — circular, training, email — target audience and date] |
| Review by BRCO / Local Risk Management | [N/A / Completed / Outstanding] | [BA to insert: date review was concluded] |
| Others | [N/A / Completed / Outstanding] | [BA to insert: any additional readiness items] |

---

### 11. SIGN OFF

**Reviewed / Concurred by**

_______________________________
[Name]
[At least L4 level — affected stakeholder]

**Approval for Implementation**
Approved / Not Approved

_______________________________
[Name]
[At least L4 level — process owner]

**Process Risk and Control Assessment**
Assessment Endorsed / Not Endorsed
Remarks (if any):

_______________________________  _______________________________
[Name]                           [Name]
Head, Group Operational          Head, Group Non-Financial Risk Management /
Risk Management                  Entity Chief Risk Officer /
                                 Head, Regional Risk / Group Chief Risk Officer

---

**[BAC NOTE TO BA]**

Sections automatically generated by BAC (review before submission): 1, 2, 3, 4, 5, 8
Sections requiring your input before submission: 6, 7, 9, 10
Section requiring formal sign-off: 11

Copy this output into the official FGRIS 004/2017_v3 Word template before submission to Group Non-Financial Risk Management.
NEEDS VERIFICATION: All clause references and regulatory summaries in Section 5 must be verified with Group Compliance before submission.

*BAC KB — PRCA Memorandum Pre-Fill Format | AGENTS@RHB 2026*
