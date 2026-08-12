# RHB GROUP AML/CFT/CPF GUIDELINES — CHEATSHEET
## BAC KB Document
**Reference:** R13_GL248 — Group AML/CFT/CPF Guidelines
**Use:** Consult alongside `CheatsheetAMLCFT.md` (BNM regulatory obligations). This file covers RHB's INTERNAL implementation of those obligations.
**Trigger:** Any project that triggers BNM AML/CFT/CPF Policy also triggers this file.

---

## ORDERING NOTE FOR BAC
This cheatsheet is ordered by BA relevance:
- **PRIMARY (C.5, C.6, C.8, C.19, C.27):** Most frequently triggered sections for digital banking projects. These directly produce FR/NFR rows. Read these first for any project involving customer data, onboarding, payments, or transactions.
- **SECONDARY (C.3, C.4, C.7, C.9–C.18, C.20–C.26):** Governance, risk framework, and specialist obligations. Relevant for PRCA narrative and risk assessment but less directly actionable at requirement level.

**Reason:** Copilot Studio retrieves top-3 results by relevance. The primary sections map directly to system requirements a BA needs to write. The secondary sections inform the PRCA risk assessment and specialist project types. This ordering ensures the most requirement-actionable content surfaces first.

---

## PART A — OVERVIEW

### A.1 Introduction
RHB Group AML/CFT/CPF Guidelines set the internal standards for how all RHB entities implement BNM's AML/CFT/CPF Policy. All Group Digital systems that touch customer transactions, onboarding, or financial data must comply.

### A.2 Applicability
All RHB Banking Group entities, subsidiaries, and branches. Includes all staff, contractors, and systems processing financial transactions or customer data.

### A.3 Scope
Customer onboarding, transaction monitoring, financial crime screening, PEP checks, STR/CTR reporting, record keeping, and third-party reliance arrangements.

### A.4 Approval & Exception
Any exception requires approval from Group Chief Compliance Officer (GCCO). Document and escalate via the Group Risk framework.

---

## PART B — GUIDELINE REQUIREMENTS

### B.1 Regulatory Requirement
RHB's internal guidelines implement BNM's AML/CFT/CPF Policy (5 Feb 2024). Where RHB's internal standards are stricter than BNM's requirements, the RHB standard prevails.

### B.2 Governing Statement and Practices
RHB adopts a Risk-Based Approach (RBA) across all AML/CFT/CPF activities. Higher-risk customers, products, and channels receive enhanced controls.

---

## PART C — GUIDING STANDARDS

---

## PRIMARY SECTIONS — Read first for all digital projects

### C.5 AML Screening Requirements
- All customers must be screened against: UN sanctions lists, OFAC, EU lists, domestic watchlists, RHB internal watchlists
- Screening must occur at: onboarding, transaction processing, periodic review triggers
- Real-time or near-real-time screening required for payment transactions
- False positive management process must be documented
- **BA requirement:** System must integrate with RHB's screening engine — do not build standalone screening
- FR example: "System shall screen all customers against Group-approved sanctions and watchlists at onboarding and at each transaction [R13_GL248 · C.5]"

### C.6 Customer Due Diligence (CDD)
- **Standard CDD** — required for all customers at onboarding:
  - Verify identity (MyKad/passport for individuals, SSM for entities)
  - Verify beneficial ownership
  - Understand nature of business and purpose of relationship
  - Obtain source of funds for higher-risk customers
- **Simplified CDD** — permitted for low-risk customers with documented justification
- **Enhanced CDD (EDD)** — mandatory for: PEPs, high-risk jurisdictions, complex ownership structures, cash-intensive businesses
- Digital onboarding systems must capture all CDD data fields and store with audit trail
- CDD data must be reviewable by compliance without requiring system access
- **BA requirement:** Design CDD data model and audit trail as part of BRD
- FR example: "System shall capture and store all CDD data fields with immutable audit trail [R13_GL248 · C.6]"

### C.8 Non-Face-to-Face (non-FTF) and Electronic KYC (eKYC)
- Digital onboarding channels are classified as non-FTF — higher inherent risk
- eKYC is permitted subject to BNM eKYC Policy compliance
- Compensating controls for non-FTF: liveness detection, document authenticity check, database verification (JPN)
- System must retain eKYC evidence (selfie, document images, verification result) with timestamp
- **BA requirement:** Flag non-FTF channel in PRCA — triggers enhanced compensating control requirements
- Refer to `CheatsheeteKYC.md` for BNM eKYC obligations in parallel
- FR example: "System shall perform liveness detection and reject static image submissions [R13_GL248 · C.8]"

### C.19 Reporting of Suspicious Activity/Transaction (STR)
- STR must be filed with Financial Intelligence and Enforcement Department (FIED) within strict timelines
- **Tipping off prohibition:** System must NOT alert the customer that an STR has been filed — enforce at system level
- System must support: internal suspicion flagging, compliance review workflow, STR filing record, tipping-off controls
- STR data must be stored separately with restricted access
- **BA requirement:** Design STR workflow with strict access controls — customer-facing staff must never see STR status
- FR example: "System shall restrict STR status visibility to authorised Compliance staff only and shall not expose STR status to customer-facing roles [R13_GL248 · C.19]"

### C.27 Record Keeping
- **Minimum retention: 6 years from end of business relationship or transaction**
- Records to retain: CDD documents, transaction records, STR/CTR filings, correspondence, screening results
- Records must be retrievable within 3 business days upon regulatory request
- System must enforce retention periods and prevent premature deletion
- **BA requirement:** Specify data retention policy and deletion controls as NFRs
- NFR example: "System shall retain all CDD and transaction records for a minimum of 6 years and shall prevent deletion before retention period expires [R13_GL248 · C.27]"

---

## SECONDARY SECTIONS — Read for risk assessment and specialist projects

### C.1 Introduction on Interpretation & Impact
- All staff involved in customer-facing or transaction-processing systems must understand AML/CFT obligations
- Systems must support RHB's ability to detect, report, and prevent financial crime
- BA must ensure any new system does not create gaps in the AML/CFT control framework

### C.2 AML/CFT/CPF Regime for the Group
- RHB operates a Group-wide AML/CFT/CPF programme
- All entities must align to Group standards — local variations require GCCO approval
- Digital systems must support the Group's consolidated financial crime monitoring

### C.3 Risk-Based Approach (RBA)
- Customer Risk Rating (CRR) must be assigned at onboarding and reviewed periodically
- Product risk must be assessed for any new product or service
- Channel risk — digital channels carry higher inherent risk and require compensating controls
- Geographic risk — transactions involving high-risk jurisdictions trigger enhanced scrutiny
- BA must ensure any new system captures data required for CRR scoring

### C.4 New Products, Services, Business Practices & Technologies
- **Any new digital product or system must undergo AML/CFT risk assessment before launch**
- BA is responsible for initiating this assessment and documenting it in the PRCA
- Assessment must cover: customer exposure, transaction types, data flows, third-party involvement
- Systems using AI/ML for customer screening must be validated and explainable

### C.7 Ultimate Beneficial Owner (UBO)
- Any system handling corporate/entity customers must capture UBO information
- UBO = natural person owning 25% or more, or exercising control
- UBO data must be stored, verified, and periodically refreshed
- System must flag UBO changes for review

### C.9 Reliance on Third Parties
- Reliance on third-party CDD is permitted but RHB remains ultimately responsible
- Third-party reliance arrangement must be documented and approved
- Third party must be subject to equivalent AML/CFT regulation
- System must be able to retrieve CDD records from third party on demand

### C.10 Correspondent Banking Business
- Applies to systems supporting correspondent banking relationships
- Enhanced due diligence required on respondent banks
- BA: flag if system processes transactions for other financial institutions

### C.11 Wire Transfer Business
- All wire transfers must capture: originator name, account number, address; beneficiary name and account number
- Threshold: full information required for transfers ≥ USD/MYR 3,000 equivalent
- Below threshold: minimum originator account number required
- System must reject or hold incomplete wire transfers for manual review
- Cross-border transfers to high-risk jurisdictions trigger enhanced monitoring

### C.12 Trade-Based Money Laundering (TBML)
- Applies to systems supporting trade finance, letters of credit, documentary collections
- Red flags: over/under-invoicing, multiple invoicing, falsely described goods
- BA: flag if system processes trade finance transactions

### C.13 General AMLA Clause
- All customer agreements, application forms, and offer letters must include the AMLA clause
- Digital onboarding systems must display and capture consent to the AMLA clause
- Clause text must be approved by Legal and Compliance before embedding in system

### C.14 Enhanced Due Diligence (EDD)
- EDD triggers: PEP status, high-risk country, unusual transaction patterns, complex ownership, negative news
- EDD requirements: senior management approval for onboarding, source of wealth/funds documentation, enhanced monitoring
- System must support EDD workflow — escalation routing, approval capture, documentation storage

### C.15 Politically Exposed Person (PEP)
- PEP screening mandatory at onboarding and periodically
- Types: Domestic PEP, Foreign PEP, International Organisation PEP, PEP Associates/Family
- Foreign PEPs = always high risk regardless of other factors
- System must: screen against PEP lists, flag PEP matches, route to EDD workflow, capture senior management approval

### C.16 On-Going Due Diligence (ODD)
- Customer profiles must be reviewed periodically based on risk rating:
  - High risk: annually minimum
  - Medium risk: every 2–3 years
  - Low risk: every 5 years
- System must trigger ODD review alerts
- Transaction monitoring feeds into ODD — unusual patterns trigger early review

### C.17 Validity Period
- CDD documents must be refreshed when expired or when risk rating changes
- System must track document expiry and trigger renewal alerts

### C.18 Management Information System (MIS)
- AML/CFT MIS must support reporting to: GCCO, Group Risk, BNM, Board
- System must generate: STR counts, CTR counts, screening alert volumes, false positive rates, EDD pipeline
- BA must ensure new systems feed into Group AML MIS — standalone reporting not acceptable

### C.20 Cash Threshold Reporting (CTR)
- CTR required for cash transactions ≥ MYR 25,000 in a single day
- System must: aggregate daily cash transactions per customer, auto-trigger CTR at threshold, file with BNM
- Structuring (deliberate splitting to avoid CTR) is a red flag — system must detect and alert

### C.21 Handling Disclosure of CTR, STR and Requisition by Authorities
- Law enforcement may request transaction records — system must support secure, auditable disclosure
- Response must go through Legal and Compliance — system must not allow direct staff disclosure without approval

### C.22 Handling Disclosure to Law Enforcement Agencies (LEAs)
- All LEA requests routed through Legal and Compliance
- System must log all disclosure requests and responses

### C.23 Tipping Off & Preservation of Secrecy
- No disclosure to customer or third party that an STR has been filed or investigation is ongoing
- System must enforce access controls preventing customer-facing staff from viewing STR status

### C.24 Periodic Reporting
- Regular AML/CFT reports required to BNM, Board, and senior management
- System must support data extraction for periodic reporting without manual compilation

### C.25 Exit Customer Relationship
- System must support customer exit workflow when AML/CFT risk is unacceptable
- Exit process: document reason, obtain approval, execute account closure, file STR if applicable

### C.26 Employee Training & Awareness Programme
- All staff with access to AML/CFT-relevant systems must complete AML/CFT training
- System access should be conditional on training completion

---

## PART D — APPENDICES

### D.1 Roles & Responsibilities
| Role | Responsibility |
|---|---|
| Group Chief Compliance Officer (GCCO) | Owns AML/CFT programme |
| Business Unit Heads | Accountable for AML/CFT compliance within their units |
| Group Digital BA | Ensures systems support AML/CFT obligations — initiated at PRCA stage |
| Group Risk | Second line oversight |
| Internal Audit | Third line review |

### D.2 Other Information
- Refer to BNM AML/CFT/CPF Policy (5 Feb 2024) for regulatory baseline
- Refer to `CheatsheetAMLCFT.md` for BNM obligation mapping
- Internal queries: escalate to Group Compliance AML/CFT team

---

## BA QUICK REFERENCE — AML/CFT Requirements by Feature

| Feature | Primary Sections | Secondary Sections |
|---|---|---|
| Customer onboarding (digital) | C.6, C.8 | C.4, C.13, C.14, C.15 |
| eKYC / biometric | C.6, C.8 | C.3 + CheatsheeteKYC.md |
| Transaction processing / payments | C.5, C.19, C.27 | C.11, C.20 |
| Corporate customer system | C.6, C.27 | C.7, C.9, C.14 |
| PEP screening | C.5, C.19 | C.15, C.14 |
| Trade finance | C.27 | C.12 |
| Any new product or channel | C.5, C.6 | C.4, C.3 |
| Data retention / audit | C.27 | C.18, C.24 |

*BAC KB — RHB Group AML/CFT/CPF Cheatsheet v2 | AGENTS@RHB 2026*
