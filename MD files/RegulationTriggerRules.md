# REGULATION TRIGGER RULES
## RASHID — KB Document
**Use:** Agent refers to this document to determine which regulations apply to a project brief.

---

## How to use this document

Read the brief. Match what the brief mentions against the trigger conditions below. Only flag a regulation if the brief clearly matches its trigger. Never flag all regulations by default.

- Unclear trigger → mark as NEEDS VERIFICATION in Confidence Summary
- No trigger → exclude the regulation entirely

---

## Trigger Conditions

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

## Risk Profile Scoring

| Profile | Condition |
|---|---|
| HIGH | 4 or more regulations triggered, OR any project involving NCII connection or biometric data |
| MEDIUM | 2–3 regulations triggered, no NCII or biometric involvement |
| LOW | Only RMiT + RHB Internal Standards triggered (always-on baseline) |

---

## Common Project Types — Quick Reference

| Project Type | Regulations Typically Triggered |
|---|---|
| Internal employee tool (no customer data) | RMiT, RHB Internal Standards |
| Internal dashboard accessing customer data | RMiT, PDPA, RHB Internal Standards |
| Customer-facing mobile app | RMiT, PDPA, FSA, RHB Internal Standards |
| Customer onboarding / account opening | RMiT, PDPA, eKYC, AML/CFT, FSA, RHB Internal Standards |
| Biometric login / facial recognition | RMiT, PDPA, eKYC, CSA (if core banking connected), RHB Internal Standards |
| Payment or fund transfer system | RMiT, PDPA, AML/CFT, FSA, CSA, RHB Internal Standards |
| Third-party data sharing / open banking | RMiT, PDPA, Open Finance Framework, FSA, RHB Internal Standards |
| Core banking system change | RMiT, PDPA, CSA, FSA, RHB Internal Standards |

---

## Dual Reporting Note — CSA 2024 + RMiT

If a project connects to NCII (core banking, payment rails), both regulations trigger and the institution has dual incident reporting obligations:

| Regulator | Report to | Timeline |
|---|---|---|
| NACSA (CSA 2024) | Chief Executive NACSA + NCII Sector Lead via NC4S | Immediately + details within 6 hours |
| BNM (RMiT) | BNM Regulatory Reporting Portal | Per RMiT significant incident thresholds |

---
*RASHID KB — Regulation Trigger Rules | AGENTS@RHB 2026*
