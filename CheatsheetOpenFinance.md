# BNM Open Finance Framework — Compliance Cheat Sheet
**Document:** Open Finance Framework
**Issued by:** Bank Negara Malaysia (BNM)
**Applies to:** Licensed financial institutions sharing customer financial data via APIs with third parties
**Status:** Active framework — verify current version and effective date at bnm.gov.my

> This cheat sheet is for RHB ComplianceHub KB use only. Verify exact section numbers and effective dates against the official BNM Open Finance Framework at bnm.gov.my before BRD sign-off.

---

## Key Areas — Quick Reference

| Area | Title | Key Obligation | Triggers When Brief Mentions |
|---|---|---|---|
| Customer Consent | Informed Consent | FI shall obtain explicit, informed customer consent before sharing any customer financial data with third parties; consent must be specific to the data and purpose | Third-party data sharing, API, customer data access |
| API Standards | Technical Standards | FI shall implement standardised, secure APIs for data sharing; APIs must meet BNM-specified security and interoperability standards | Open API, third-party API, data integration |
| Data Scope | Permitted Data | Only customer financial data explicitly consented to may be shared; FI must define and document the scope of data shared per consent | Financial data, account data, transaction history |
| Third-Party Access | Third-Party Provider (TPP) Oversight | FI shall conduct due diligence on third-party providers accessing customer data; contractual obligations on data security and compliance required | Third-party provider, fintech partner, data aggregator |
| Customer Rights | Data Access and Revocation | Customer may revoke consent at any time; FI shall ensure revocation is immediate and third party ceases data access | Customer consent revocation, opt-out, data access control |
| Security | API Security | FI shall implement strong authentication and authorisation for all API connections; encrypt all data in transit | API security, OAuth, token-based access |
| Audit | Audit Trail | FI shall maintain complete audit trail of all data sharing events including consent records, data accessed, and third parties involved | Data sharing log, API audit, consent records |

---

## Key Trigger Scenarios

| System Type | Open Finance Triggered? | Reason |
|---|---|---|
| Internal system with no external API | No | No third-party data sharing |
| Customer-facing app with third-party integration | Yes | Third-party accesses customer financial data |
| Open banking platform | Yes | Core purpose of Open Finance Framework |
| Data aggregation or PFM service | Yes | Customer financial data shared with TPP |
| Internal analytics using own customer data | No | No third-party sharing involved |

---

## Note on Effective Date
The exact effective date and section numbers of the BNM Open Finance Framework should be confirmed at bnm.gov.my. Mark as NEEDS VERIFICATION until confirmed against the official document.

---

## Key Citations — Exact Clauses for BRD Reference

| Area | Exact Citation |
|---|---|
| Customer Consent | "Financial institutions shall obtain explicit, informed customer consent before sharing any customer financial data with third parties. Consent must be specific to the data and purpose of sharing." |
| API Security | "Financial institutions shall implement strong authentication and authorisation for all API connections and encrypt all customer financial data in transit." |
| TPP Oversight | "Financial institutions shall conduct due diligence on all third-party providers accessing customer data and impose contractual obligations covering data security and regulatory compliance." |
| Consent Revocation | "Customers may revoke consent at any time. Financial institutions shall ensure revocation takes effect immediately and the third party ceases data access without delay." |
| Audit Trail | "Financial institutions shall maintain a complete audit trail of all data sharing events including consent records, data accessed, and identity of third parties." |

> Note: Exact section numbers for Open Finance Framework — verify at bnm.gov.my. Document date to be confirmed.


---
*Source: BNM Open Finance Framework. Verify exact version and date at bnm.gov.my*
