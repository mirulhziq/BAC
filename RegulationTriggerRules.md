# REGULATION TRIGGER RULES
## BAC — KB Document
**Version:** v2 — Updated to include RHB internal document routing
**Use:** Agent refers to this document to determine which regulations and RHB internal documents apply to a project brief.

---

## How to use this document

Read the brief. Match what the brief mentions against the trigger conditions below.
- Only flag a regulation if the brief clearly matches its trigger
- Never flag all regulations by default
- Unclear trigger → mark as NEEDS VERIFICATION in Confidence Summary
- No trigger → exclude the regulation entirely
- Source cannot be read → mark as KB SOURCE UNAVAILABLE. Never treat an unreadable source as "no trigger"

**File names in this document must match the KB exactly.** A reference to a file that does not exist returns nothing from retrieval, which is indistinguishable from a regulation that does not apply. If a routed file name in this document does not resolve, stop and report it — do not continue with the regulations you could read.

After flagging BNM regulations, check the RHB Internal Document Routing section to determine which RHB internal cheatsheets BAC should also consult.

---

## BNM REGULATION TRIGGER CONDITIONS

| Regulation | Doc Date | Trigger — only flag if brief mentions... |
|---|---|---|
| BNM RMiT Policy | 28 Nov 2025 | Any RHB Group Digital system — triggers for ALL projects without exception |
| PDPA 2010 + Amendment 2024 | Phased Jan–Jun 2025 | Any personal data — customer, employee, or third-party; biometric data always triggers this |
| Cyber Security Act 2024 | Eff. 26 Aug 2024 | System is or connects to NCII — core banking, payment rails, critical financial infrastructure |
| BNM eKYC Policy | 15 Apr 2024 | Customer identity verification, digital onboarding, biometric authentication, MyKad scan, facial recognition |
| BNM AML/CFT/CPF Policy | 5 Feb 2024 | Customer due diligence, account opening, transaction monitoring, financial crime screening, PEP checks |
| BNM Open Finance Framework | Verify at BNM | Third-party API access to customer financial data, open banking, data aggregation, PFM |
| FSA 2013 | 30 Jun 2013 | System directly supports licensed financial services — payments, deposits, credit, insurance, fund transfers |
| RHB Internal Standards | Internal | Any RHB Group Digital system — triggers for ALL projects without exception |

---

## RHB INTERNAL DOCUMENT ROUTING

After determining which BNM regulations apply, BAC must also consult the following RHB internal documents. These are NOT additional regulatory flags — they tell BAC which internal implementation cheatsheet to read alongside the BNM obligation.

| RHB Internal Document | When to consult | Relationship to BNM trigger |
|---|---|---|
| `CheatsheetRHBAMLCFT.md` | Whenever BNM AML/CFT/CPF Policy triggers | RHB's internal implementation of BNM AML/CFT obligations. Consult alongside `CheatsheetAMLCFT.md`. RHB standards may be stricter than BNM — both apply |
| `CheatsheetRHBTechCyber.md` | ALL projects — triggers without exception alongside RMiT | RHB's internal technology and cyber risk standards. Provides Information Security NFRs for BRD. Consult alongside `CheatsheetRMiT.md` |
| `CheatsheetRHBPRCA.md` | Stage 5 always — not a trigger condition | PRCA process guideline. BAC reads this when generating the PRCA Memorandum regardless of which regulations were triggered |
| `PRCAMemoFormat.md` | Stage 5 always — when BA types PRCA | The actual PRCA memorandum pre-fill template. BAC generates the memo using this file |

**Important note for BAC:** When a BA asks about AML/CFT requirements, provide information from BOTH `CheatsheetAMLCFT.md` (BNM regulatory obligation) AND `CheatsheetRHBAMLCFT.md` (RHB internal implementation). Label the source clearly — "BNM requirement" vs "RHB internal standard". Same applies for Technology and Cyber Risk queries.

---

## Risk Profile Scoring

| Profile | Condition |
|---|---|
| HIGH | 4 or more regulations triggered, OR any project involving NCII connection or biometric data |
| MEDIUM | 2–3 regulations triggered, no NCII or biometric involvement |
| LOW | Only RMiT + RHB Internal Standards triggered (always-on baseline) |

---

## Common Project Types — Quick Reference

| Project Type | BNM Regulations Triggered | RHB Internal Docs to Consult |
|---|---|---|
| Internal employee tool (no customer data) | RMiT, RHB Internal Standards | CheatsheetRHBTechCyber.md |
| Internal dashboard accessing customer data | RMiT, PDPA, RHB Internal Standards | CheatsheetRHBTechCyber.md |
| Customer-facing mobile app | RMiT, PDPA, FSA, RHB Internal Standards | CheatsheetRHBTechCyber.md |
| Customer onboarding / account opening | RMiT, PDPA, eKYC, AML/CFT, FSA, RHB Internal Standards | CheatsheetRHBAMLCFT.md, CheatsheetRHBTechCyber.md |
| Biometric login / facial recognition | RMiT, PDPA, eKYC, CSA (if core banking connected), RHB Internal Standards | CheatsheetRHBTechCyber.md |
| Payment or fund transfer system | RMiT, PDPA, AML/CFT, FSA, CSA, RHB Internal Standards | CheatsheetRHBAMLCFT.md, CheatsheetRHBTechCyber.md |
| Third-party data sharing / open banking | RMiT, PDPA, Open Finance Framework, FSA, RHB Internal Standards | CheatsheetRHBTechCyber.md |
| Core banking system change | RMiT, PDPA, CSA, FSA, RHB Internal Standards | CheatsheetRHBTechCyber.md |

---

## Dual Reporting Note — CSA 2024 + RMiT

If a project connects to NCII (core banking, payment rails), both regulations trigger and the institution has dual incident reporting obligations:

| Regulator | Report to | Timeline |
|---|---|---|
| NACSA (CSA 2024) | Chief Executive NACSA + NCII Sector Lead via NC4S | Immediately + details within 6 hours |
| BNM (RMiT) | BNM Regulatory Reporting Portal | Per RMiT significant incident thresholds |

---

## Dual Source Note — AML/CFT

When AML/CFT triggers, BAC must consult two documents:
1. `CheatsheetAMLCFT.md` — BNM AML/CFT/CPF Policy obligations (what the regulation requires)
2. `CheatsheetRHBAMLCFT.md` — RHB Group AML/CFT/CPF Guidelines (how RHB implements those obligations internally)

Where RHB's internal standard is stricter than BNM's requirement, the RHB standard applies. Flag both sources when generating FR/NFR rows related to AML/CFT.

---
*BAC KB — Regulation Trigger Rules v2 | AGENTS@RHB 2026*
