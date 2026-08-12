# RHB TECHNOLOGY & CYBER RISK MANAGEMENT GUIDELINE — CHEATSHEET
## BAC KB Document
**Reference:** R07_GL298 — Technology & Cyber Risk Management Guideline
**Use:** Consult alongside `CheatsheetRMiT.md` (BNM RMiT obligations). This file covers RHB's INTERNAL technology and cyber risk standards.
**Trigger:** ALL RHB Group Digital projects — triggers without exception alongside RMiT.

---

## ORDERING NOTE FOR BAC
This cheatsheet is ordered by BA relevance:
- **PRIMARY (C.3 — Information Security):** 16 principles directly actionable by BAs writing system requirements. Read this first for any digital project.
- **SECONDARY (C.1 — Technology Risk, C.2 — Cyber Risk):** Governance and management frameworks. Relevant for risk assessment and PRCA but less directly actionable at requirement level.

**Reason:** Copilot Studio retrieves top-3 results by relevance. Information Security principles map directly to FR/NFR rows. Technology and Cyber Risk principles inform the PRCA and risk assessment narrative. This ordering ensures the most requirement-actionable content surfaces first.

---

## PART A — OVERVIEW

### A.1 Introduction
RHB's Technology & Cyber Risk Management Guideline sets internal standards for managing technology risk, cyber risk, and information security across all Group Digital systems. Applies to all new developments, enhancements, and third-party integrations.

### A.2 Applicability
All RHB Group entities, IT systems, digital channels, third-party service providers, and outsourced arrangements. Includes cloud-hosted systems and SaaS platforms used by RHB.

### A.3 Scope
Technology risk management, cyber risk management, information security management — covering the full system lifecycle from design to decommissioning.

### A.4 Approval and Exception
Technology risk exceptions require approval from Group Chief Information Security Officer (GCISO) and Group Technology Risk. Document exceptions in the PRCA.

---

## PRIMARY — C.3 INFORMATION SECURITY MANAGEMENT

### C.3.1 Information Security Policy
- All systems must comply with RHB Group Information Security Policy
- Security requirements must be defined at design stage — not retrofitted
- BA must include security requirements in BRD as NFRs
- Policy owner: Group Information Security

### C.3.2 Organisation of Information Security
- Security roles and responsibilities must be defined for every new system
- System owner, data owner, and security custodian must be assigned before go-live
- BA must identify and document these roles in the PRCA

### C.3.3 Human Resource Security
- All staff and contractors with system access must complete security awareness training before access is granted
- Background checks required for roles with privileged access
- Leavers must have access revoked within 24 hours — system must support automated deprovisioning

### C.3.4 Asset Management
- All IT assets (hardware, software, data) must be inventoried and classified
- Data classification: Public / Internal / Confidential / Restricted
- System must enforce handling controls based on data classification
- Customer data = Confidential minimum; financial transaction data = Restricted
- BA must specify data classification for every data element the system handles

### C.3.5 Access Control
- **Principle of least privilege** — users access only what they need for their role
- Role-based access control (RBAC) mandatory for all systems
- Privileged access (admin/root) requires: additional authentication, time-limited sessions, full audit logging
- Shared accounts prohibited — every user must have a unique ID
- Access reviews mandatory: quarterly for privileged, annually for standard users
- System must enforce: password complexity, session timeout, account lockout after failed attempts
- BA must design access control matrix as part of BRD

### C.3.6 Cryptography
- All data in transit must use TLS 1.2 minimum (TLS 1.3 preferred)
- All data at rest containing customer or financial data must be encrypted
- Encryption keys must be managed by RHB Group Key Management — do not use application-level key storage
- Hashing of passwords: bcrypt or Argon2 — MD5 and SHA-1 prohibited
- BA must specify encryption requirements as NFRs

### C.3.7 Physical and Environmental Security
- Applies to on-premise systems — data centre access controls, environmental monitoring
- For cloud systems: BA must confirm cloud provider meets equivalent physical security standards (SOC 2 Type II or equivalent)
- Relevant for PRCA operational readiness section

### C.3.8 Operations Security
- Change management: all system changes must follow RHB Change Advisory Board (CAB) process
- Patch management: critical vulnerabilities must be patched within 72 hours
- Capacity management: system must be designed with headroom for peak load (minimum 30% buffer)
- Logging and monitoring: all system events must be logged; logs retained minimum 12 months online, 6 years archived
- Separation of environments: development, UAT, and production must be strictly separated — no production data in non-production environments

### C.3.9 Communications Security
- Network segmentation: customer-facing systems must be isolated in DMZ
- Firewall rules must follow least-privilege — default deny
- Remote access: VPN with MFA mandatory
- Wireless networks: WPA3 minimum for internal networks
- API security: all APIs must authenticate, rate-limit, and log requests

### C.3.10 System Acquisition, Development and Maintenance
- Security requirements must be defined before development begins — BA responsibility
- Secure coding standards must be followed: OWASP Top 10 minimum
- Security testing mandatory before go-live: VAPT (Vulnerability Assessment and Penetration Testing)
- VAPT must be conducted by approved RHB vendor — results reviewed by Group IS
- Third-party software: security assessment required before procurement
- BA must include VAPT requirement in project timeline and PRCA

### C.3.11 Supplier Relationships
- All technology vendors and outsourced service providers must meet RHB's third-party security standards
- Vendor security assessment required before engagement
- Security obligations must be contractually binding
- BA must flag any third-party integrations in BRD and PRCA

### C.3.12 Information Security Incident Management
- All security incidents must be reported to Group IS within 1 hour of detection
- System must support incident logging and evidence preservation
- Forensic readiness: logs must be tamper-proof and available for investigation
- BA must design incident notification capability into system (alerts to operations team)

### C.3.13 Information Security Aspects of Business Continuity Management
- System must have a documented Business Continuity Plan (BCP) and Disaster Recovery Plan (DRP)
- RTO (Recovery Time Objective) and RPO (Recovery Point Objective) must be defined and tested
- Critical systems: RTO ≤ 4 hours, RPO ≤ 1 hour (verify against business requirements)
- BA must specify RTO/RPO requirements as NFRs
- DR testing: annual minimum

### C.3.14 Compliance
- System must support compliance with all applicable regulations — PDPA, RMiT, CSA, AML/CFT
- Compliance requirements must be traceable to system controls
- Audit evidence must be automatically generated and retained — do not rely on manual records
- BA is responsible for compliance mapping in BRD

### C.3.15 Cyber Resilience
- Systems must be designed to continue operating in degraded mode during cyber incidents
- Resilience requirements: failover capability, circuit breakers, graceful degradation
- Threat modelling should be conducted at design stage for high-risk systems
- BA must specify resilience requirements as NFRs

### C.3.16 Cloud Adoption Governance
- Cloud deployments must comply with RHB Cloud Security Framework
- Approved cloud providers only — check with Group Technology before selecting provider
- Shared responsibility model must be understood and documented
- Data sovereignty: customer data must remain in Malaysia unless GCISO approved otherwise
- BA must complete Cloud Security Checklist for any cloud-hosted component

---

## SECONDARY — C.1 TECHNOLOGY RISK MANAGEMENT

### C.1.1 Principle 1: Strategy and Governance
- Technology risk appetite set by Board — all systems must operate within approved risk appetite
- Material technology risks require Board or senior management approval
- BA must assess whether new system introduces technology risk above current appetite
- Relevant for PRCA risk rating section

### C.1.2 Principle 2: Development and Procurement
- All technology development and procurement follows RHB Technology Governance framework
- New system proposals require Technology Architecture Review before development
- Open-source components: security assessment and licence review required
- BA must obtain Architecture Review Board (ARB) sign-off for new systems

### C.1.3 Principle 3: Infrastructure Management
- Infrastructure changes follow CAB process
- Single points of failure must be eliminated for critical systems
- Infrastructure must be documented in Configuration Management Database (CMDB)
- BA must specify infrastructure requirements and redundancy needs in BRD

### C.1.4 Principle 4: IT Services Management
- ITIL-aligned service management for all production systems
- Incident, problem, and change management processes apply
- SLA for system availability must be defined and monitored
- BA must define availability SLA as NFR

### C.1.5 Principle 5: Control and Monitoring
- Continuous monitoring of all production systems
- KRIs (Key Risk Indicators) must be defined for material technology risks
- Automated alerting for threshold breaches
- BA must specify monitoring requirements and alert thresholds in BRD

---

## SECONDARY — C.2 CYBER RISK MANAGEMENT

### C.2.1 Principle 1: Identification
- Cyber risk assessment mandatory for all new systems
- Asset inventory must include all digital assets, data flows, and dependencies
- Threat modelling for high-risk systems
- BA must complete cyber risk identification as part of PRCA

### C.2.2 Principle 2: Protection
- Defence-in-depth: multiple layers of security controls
- Zero-trust architecture principles for new system design
- Data Loss Prevention (DLP) controls for systems handling sensitive data
- BA must specify protective controls in BRD NFR section

### C.2.3 Principle 3: Detection
- Security event logging mandatory — all authentication, authorisation, data access events
- SIEM integration required for systems handling customer or financial data
- Anomaly detection for unusual access patterns
- BA must ensure system generates logs in format compatible with RHB SIEM

### C.2.4 Principle 4: Response
- Incident response plan must be documented before go-live
- System must support forensic preservation of evidence
- Crisis communication plan for significant cyber incidents
- BA must include incident response requirements in PRCA operational readiness

### C.2.5 Principle 5: Recovery
- Recovery plan tested annually minimum
- RTO/RPO must be validated through DR testing
- Post-incident review mandatory — lessons learned documented and actioned

---

## BA QUICK REFERENCE — Information Security NFRs by Feature

| Feature | Key IS Principles | NFR Examples |
|---|---|---|
| User authentication | C.3.5 | MFA mandatory, session timeout 15 min idle, lockout after 5 failures |
| Data storage | C.3.4, C.3.6 | Encrypt at rest (AES-256), classify as Confidential/Restricted |
| Data transmission | C.3.6, C.3.9 | TLS 1.2 minimum, no sensitive data in URLs |
| API integration | C.3.9, C.3.10 | Authentication required, rate limiting, request logging |
| Audit logging | C.3.8, C.2.3 | All events logged, retained 12 months online/6 years archive |
| Access management | C.3.5 | RBAC, least privilege, quarterly privileged access review |
| Third-party vendor | C.3.11 | Security assessment before engagement, contractual obligations |
| Cloud hosting | C.3.16 | Approved provider, data sovereignty Malaysia, Cloud Security Checklist |
| Availability | C.1.4, C.3.13 | Define RTO/RPO, DR tested annually |
| Security testing | C.3.10 | VAPT before go-live by approved vendor |

*BAC KB — RHB Technology & Cyber Risk Cheatsheet | AGENTS@RHB 2026*
