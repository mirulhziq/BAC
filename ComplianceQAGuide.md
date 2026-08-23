# COMPLIANCE Q&A GUIDE
## BAC — Business Analyst CoPilot KB Document
**Use:** BAC refers to this when answering L1 Quick Guidance queries — direct compliance questions from RHB Business Analysts with no project brief.
**After every L1 answer:** End with — "Do you have a project brief you would like me to analyse?"
**NEEDS VERIFICATION:** Add this flag to any answer that involves interpretation or cannot be confirmed precisely from this KB. Format: append "NEEDS VERIFICATION — confirm with Group Compliance" at the end of the answer. Use it only when the source was found — it is a non-blocking flag.
**KB SOURCE UNAVAILABLE:** Use this instead whenever the source could not be read at all — the file is missing from the KB, not indexed, or retrieval returned nothing. Format: "KB SOURCE UNAVAILABLE — I could not retrieve [source]. I have not answered from general knowledge. Escalate to Group Compliance, and report the missing source to the BAC team." This is blocking: do not give a partial answer alongside it.
**No answer found:** Never answer from general knowledge and never infer an answer from a related regulation. If this guide and the cheatsheets have nothing on the question, say so explicitly — an absent answer is not evidence that no obligation exists.
**Regulations covered by BAC:** BNM RMiT (28 Nov 2025), PDPA 2010 + 2024 Amendment, Cyber Security Act 2024, BNM eKYC Policy (15 Apr 2024), BNM AML/CFT/CPF Policy (5 Feb 2024), BNM Open Finance Framework, FSA 2013, RHB Internal Standards (R13_GL248, R07_GL298, R06_GL247).
**Escalation:** For questions outside these regulations or requiring legal determination, direct BA to Group Compliance.

---

## PDPA 2010 + 2024 Amendment

| Question | Answer |
|---|---|
| Does PDPA apply to employee data? | Yes. PDPA 2010 covers personal data processed in commercial transactions. Employee data processed by RHB in the employment context is covered. Biometric employee data (e.g. fingerprint attendance) is sensitive personal data requiring explicit consent. |
| What is the breach notification requirement? | From June 2025: notify JPDP as soon as practicable after a breach is believed to have occurred. If breach likely causes significant harm — also notify affected data subjects without unnecessary delay (Section 12A, 12B). Documented breach notification plan is mandatory for any system handling personal data. |
| Do we need a DPO? | From June 2025: yes, if conducting large-scale personal data processing. Appoint at least one DPO and notify JPDP of appointment (Section 12). |
| What counts as biometric data? | Any personal data from technical processing of physical, physiological, or behavioural characteristics — fingerprints, facial recognition data, voice patterns (Section 4, Amendment 2024). |
| What is the max penalty? | RM1,000,000 fine and/or 3 years imprisonment for breach of data protection principles (Sections 6–12). |
| When did the 2024 Amendment take effect? | Phased implementation — January to June 2025. Key provisions: DPO appointment, breach notification, data subject rights, cross-border transfer restrictions. |
| What are data subject rights under the 2024 Amendment? | Right to access, correct, withdraw consent, and object to processing. Systems must support these requests within a reasonable timeframe. NEEDS VERIFICATION — confirm exact timelines with Group Compliance. |
| Are there cross-border data transfer restrictions? | Yes. Personal data may only be transferred outside Malaysia to countries with adequate data protection laws or with data subject consent. NEEDS VERIFICATION — confirm approved country list with Group Compliance. |
| Does PDPA apply to personal use? | No. PDPA does not cover personal data processed purely for personal or domestic purposes. It applies to commercial transactions only. |

---

## BNM RMiT (28 Nov 2025)

| Question | Answer |
|---|---|
| Does RMiT apply to all RHB systems? | Yes. All BNM-regulated financial institutions must comply with RMiT for all technology systems. No exemptions for internal tools. Effective 28 Nov 2025. |
| How many domains does RMiT cover? | RMiT covers 8 technology risk domains including governance, cybersecurity, resilience, IT service management, and cloud. |
| What does RMiT say about MFA? | MFA is mandatory for all privileged access, remote access, and internet-facing customer authentication. MFA must be resistant to interception — unencrypted SMS OTP alone is not compliant (Domain 10). |
| How long must logs be retained? | SIEM logs must be retained for a minimum of 3 years (Domain 10, Section 10.31–10.45). |
| When must we report a cyber incident to BNM? | Significant cybersecurity incidents must be reported to BNM via the BNM Regulatory Reporting Portal. Refer to RMiT for significance thresholds — NEEDS VERIFICATION on exact thresholds. |
| What counts as a significant incident? | Incidents that materially disrupt services, affect a large number of customers, involve data breach, or trigger regulatory notification. NEEDS VERIFICATION — confirm threshold with Group Technology Risk. |
| What is the patch management requirement? | Critical vulnerabilities must be patched within 72 hours. High vulnerabilities within 30 days. (RMiT Domain 10). |
| Does RMiT cover cloud? | Yes. Appendix 10 covers cloud risk management — FIs must assess cloud service provider compliance, ensure data residency in Malaysia, and apply security baseline controls. |

---

## Cyber Security Act 2024

| Question | Answer |
|---|---|
| When did CSA 2024 take effect? | 26 August 2024. |
| What is an NCII entity? | National Critical Information Infrastructure entity. Financial institutions including banks and payment systems are classified as NCII entities. |
| What is the 6-hour rule? | Within 6 hours of detecting a cybersecurity incident, NCII entities must submit detailed particulars to the National Cyber Coordination and Command Center System (NC4S) — the government's centralised incident reporting portal. |
| Who is the NCII Sector Lead for financial services? | Bank Negara Malaysia (BNM) is the NCII Sector Lead for the financial services sector. |
| Do we report to BNM or NACSA? | Both, if the system is NCII-connected. Report to NACSA under CSA 2024 via NC4S, AND to BNM under RMiT. These are separate and independent obligations. |
| What are the penalties for missing the 6-hour deadline? | Failure to comply with CSA 2024 incident reporting obligations can result in regulatory action by NACSA. NEEDS VERIFICATION — confirm penalty schedule with Group Legal. |

---

## BNM eKYC Policy (15 Apr 2024)

| Question | Answer |
|---|---|
| When did the eKYC policy take effect? | 15 April 2024. |
| What is liveness detection? | A biometric verification technique to confirm the user is a real, live person during digital onboarding. BNM eKYC requires liveness detection to meet iBETA PAD Level 2 or equivalent standard. |
| What documents are acceptable for eKYC? | For Malaysian nationals: MyKad (front and back). For non-Malaysians: passport. For legal persons: SSM registration documents. NEEDS VERIFICATION — confirm full list with Group Compliance. |
| Does eKYC policy cover legal persons? | Yes. The April 2024 revision expanded scope from individuals only to include legal persons (companies). |
| Is AI-based KYC allowed? | Yes, but FIs must ensure AI/ML verification solutions are accurate, auditable, and regularly tested for bias and performance degradation. |
| What is the risk classification of digital onboarding? | Digital onboarding is classified as non-face-to-face (non-FTF) — higher inherent risk. Compensating controls are required including liveness detection, document authenticity check, and database verification. |

---

## BNM AML/CFT/CPF Policy (5 Feb 2024)

| Question | Answer |
|---|---|
| What is CDD? | Customer Due Diligence — FI must identify and verify customer identity before establishing a business relationship. Must be maintained on an ongoing basis throughout the relationship. |
| What is EDD? | Enhanced Due Diligence — applied to high-risk customers including politically exposed persons (PEPs), correspondent banking relationships, high-risk jurisdictions, and complex transactions. Requires senior management approval for onboarding. |
| What is a PEP? | Politically Exposed Person — an individual entrusted with a prominent public function. Types: Domestic PEP, Foreign PEP, International Organisation PEP, and their associates and family members. Foreign PEPs are always classified as high risk. |
| What is UBO? | Ultimate Beneficial Owner — a natural person who ultimately owns or controls 25% or more of a legal entity, or who exercises effective control over the entity. UBO identification is mandatory for all corporate customers. |
| How long must AML records be kept? | Minimum 6 years from end of business relationship or transaction date. Records must be retrievable within 3 business days upon regulatory request. |
| What is an STR? | Suspicious Transaction Report — FIs must submit STRs to BNM's Financial Intelligence and Enforcement Department (FIED) when suspicious activity is detected. Tipping off the customer is prohibited. |
| What is CTR? | Cash Threshold Report — mandatory for cash transactions of MYR 25,000 or more in a single day. System must aggregate daily cash transactions per customer and auto-trigger CTR at threshold. |
| What is the Risk-Based Approach? | RBA is the fundamental principle of AML/CFT — FIs allocate resources and controls proportional to the risk level of each customer, product, and channel. Higher risk = enhanced controls. Lower risk = simplified measures with justification. |

---

## BNM Open Finance Framework

| Question | Answer |
|---|---|
| What is the Open Finance Framework? | BNM's framework governing how licensed FIs share customer financial data with third parties via APIs. Requires explicit customer consent, secure APIs, and TPP (Third Party Provider) due diligence. |
| Who does it apply to? | Licensed banks, insurance companies, and payment system operators under BNM supervision. |
| What is required for API sharing? | Explicit customer consent, secure API design, TPP registration and due diligence, data minimisation, and audit logging of all data sharing. NEEDS VERIFICATION — confirm current TPP registration process with Group Digital. |

---

## FSA 2013 (Financial Services Act)

| Question | Answer |
|---|---|
| What does FSA 2013 govern? | FSA 2013 regulates licensed financial institutions in Malaysia — banks, insurers, and payment system operators. It governs licensed activities including accepting deposits, providing credit, payment services, and fund management. |
| Which RHB projects trigger FSA? | Any system that directly supports licensed financial services — payments, deposits, credit, insurance, fund transfers. Internal tools with no customer-facing financial function do not trigger FSA. |
| What are the key FSA obligations for digital systems? | Product approval requirements for new financial products, consumer protection obligations, fit-and-proper requirements for key personnel, and compliance with BNM directives issued under FSA. NEEDS VERIFICATION — confirm specific product approval requirements with Group Compliance. |

---

## RHB Internal Standards

| Question | Answer |
|---|---|
| What RHB internal standards does BAC cover? | Three RHB internal guidelines: R13_GL248 Group AML/CFT/CPF Guidelines, R07_GL298 Technology & Cyber Risk Management Guideline, R06_GL247 Process Risk and Control Assessment Guideline. |
| What is the PRCA? | Process Risk and Control Assessment — RHB's mandatory internal gate that every new or revised process must pass before implementation. BA submits a PRCA Memorandum to Group Non-Financial Risk Management for sign-off. |
| What is the PRCA Memorandum template? | FGRIS 004/2017_v3 (Updated 22.08.2024) — the official RHB memorandum template for PRCA submission. BAC generates a pre-filled draft of this template at Stage 5. |
| What is R07_GL298? | RHB Technology & Cyber Risk Management Guideline — covers technology risk, cyber risk, and information security management for all Group Digital systems. Applies to every project. |
| What is R13_GL248? | RHB Group AML/CFT/CPF Guidelines — RHB's internal implementation of BNM AML/CFT obligations. Applies to any project involving customer onboarding, transactions, or financial crime controls. |

---

## General

| Question | Answer |
|---|---|
| What is the difference between eKYC and AML? | eKYC (Electronic Know-Your-Customer) is the digital method of verifying customer identity during onboarding. AML (Anti-Money Laundering) is the broader framework of controls to detect and prevent financial crime. eKYC is a tool used within the AML/CDD process — they are linked but separate obligations. |
| What is NCII? | National Critical Information Infrastructure — systems whose disruption would have a serious impact on national security, economy, public health, or safety. Core banking and payment systems qualify. |
| What is NEEDS VERIFICATION? | A flag BAC adds to any answer that involves interpretation or cannot be confirmed precisely from the knowledge base. It means the BA must confirm the flagged point with Group Compliance before proceeding. It does not block the BA from continuing their work. |
| What is KB SOURCE UNAVAILABLE? | A flag BAC adds when it could not read the source at all — the regulation document is missing from the knowledge base, not yet indexed, or retrieval returned nothing. Unlike NEEDS VERIFICATION it IS blocking: the output is incomplete and must not be submitted. Report it to the BAC team so the source can be restored, and escalate the compliance point to Group Compliance in the meantime. |
| If BAC says nothing about a regulation, does that mean it does not apply? | No. A regulation is only ruled out when BAC states it does not apply and gives a reason. Silence, an empty answer, or a KB SOURCE UNAVAILABLE flag mean BAC could not check — not that there is no obligation. |
| What regulations does BAC cover? | BNM RMiT (28 Nov 2025), PDPA 2010 + 2024 Amendment, Cyber Security Act 2024, BNM eKYC Policy (15 Apr 2024), BNM AML/CFT/CPF Policy (5 Feb 2024), BNM Open Finance Framework, FSA 2013, RHB Internal Standards (R13_GL248, R07_GL298, R06_GL247). |
| How do I escalate to Group Compliance? | For questions requiring legal determination, exception approval, or outside BAC's covered regulations — contact Group Compliance directly via RHB internal directory. For PRCA review, submit through Group Non-Financial Risk Management. |

---

*BAC KB — Compliance Q&A Guide | AGENTS@RHB 2026*
