# COMPLIANCE Q&A GUIDE
## RHB ComplianceHub — KB Document
**Use:** Agent refers to this when answering Stage 0b general compliance questions without a project brief.

---

## Common Questions — Quick Reference

### PDPA

| Question | Answer |
|---|---|
| Does PDPA apply to employee data? | Yes. PDPA 2010 covers personal data in commercial transactions. Employee data processed by RHB in employment context is covered. Biometric employee data (e.g. fingerprint attendance) is sensitive personal data requiring explicit consent. |
| What is the breach notification requirement? | From June 2025: notify JPDP as soon as practicable. If breach likely causes significant harm — also notify affected data subjects without unnecessary delay (Section 12A, 12B). |
| Do we need a DPO? | From June 2025: yes, if conducting large-scale personal data processing. Appoint at least one DPO and notify JPDP of appointment (Section 12). |
| What counts as biometric data? | Any personal data from technical processing of physical, physiological, or behavioural characteristics — fingerprints, facial recognition data, voice patterns (Section 4, Amendment 2024). |
| What is the max penalty? | RM1,000,000 fine and/or 3 years imprisonment for breach of data protection principles (Sections 6–12). |

---

### BNM RMiT

| Question | Answer |
|---|---|
| Does RMiT apply to all RHB systems? | Yes. All BNM-regulated FIs must comply with RMiT for all technology systems. No exemptions for internal tools. |
| What does RMiT say about MFA? | MFA is mandatory for all privileged access, remote access, and internet-facing customer authentication. MFA must be resistant to interception — unencrypted SMS OTP alone is not compliant (Domain 10). |
| How long must logs be retained? | SIEM logs must be retained for a minimum of 3 years (Domain 10, Section 10.31–10.45). |
| When must we report a cyber incident to BNM? | Significant cybersecurity incidents must be reported to BNM via the BNM Regulatory Reporting Portal. Refer to RMiT for significance thresholds. |
| Does RMiT cover cloud? | Yes. Appendix 10 covers cloud risk management — FIs must assess cloud service provider compliance, ensure data residency, and apply security baseline controls. |

---

### Cyber Security Act 2024

| Question | Answer |
|---|---|
| What is an NCII entity? | National Critical Information Infrastructure entity. Financial institutions including banks and payment systems are classified as NCII entities. |
| What is the 6-hour rule? | Within 6 hours of detecting a cybersecurity incident, NCII entities must submit detailed particulars to the National Cyber Coordination and Command Center System (NC4S). |
| Do we report to BNM or NACSA? | Both, if the system is NCII-connected. Report to NACSA under CSA 2024 and to BNM under RMiT. These are separate obligations. |
| When did CSA 2024 take effect? | 26 August 2024. |

---

### BNM eKYC

| Question | Answer |
|---|---|
| What is liveness detection? | A biometric verification technique to confirm the user is a real, live person during onboarding. BNM eKYC requires liveness detection to meet iBETA PAD Level 2 or equivalent. |
| Does eKYC policy cover legal persons? | Yes. The April 2024 revision expanded scope from individuals only to include legal persons (companies). |
| Is AI-based KYC allowed? | Yes, but FIs must ensure AI/ML verification solutions are accurate, auditable, and regularly tested for bias and performance degradation. |

---

### BNM AML/CFT

| Question | Answer |
|---|---|
| What is CDD? | Customer Due Diligence — FI must identify and verify customer identity before establishing a business relationship. Must be maintained on an ongoing basis. |
| What is EDD? | Enhanced Due Diligence — applied to high-risk customers including politically exposed persons (PEPs), correspondent banking relationships, and complex transactions. |
| How long must AML records be kept? | Minimum 6 years from end of business relationship or transaction date. |
| What is an STR? | Suspicious Transaction Report — FIs must submit STRs to BNM's Financial Intelligence and Enforcement Department (FIED) when suspicious activity is detected. |

---

### General

| Question | Answer |
|---|---|
| What is the difference between eKYC and AML? | eKYC (Electronic Know-Your-Customer) is the digital method of verifying customer identity during onboarding. AML (Anti-Money Laundering) is the broader framework of controls to detect and prevent financial crime. eKYC is a tool used within the AML/CDD process — they are linked but separate obligations. |
| What is NCII? | National Critical Information Infrastructure — systems whose disruption would have a serious impact on national security, economy, public health, or safety. Core banking and payment systems qualify. |
| What is the Open Finance Framework? | BNM's framework governing how licensed FIs share customer financial data with third parties via APIs. Requires explicit customer consent, secure APIs, and TPP due diligence. |

---
*RHB ComplianceHub KB — Compliance Q&A Guide | AGENTS@RHB 2026*
