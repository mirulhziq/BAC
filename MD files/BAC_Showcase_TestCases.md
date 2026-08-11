# BAC — Business Analyst CoPilot
## Showcase Test Cases
**Event:** Agents@RHB Hackathon 2026 — Copilot Edition
**Date:** 7 July 2026
**Team:** Amirul Haziq · Muhammad Azim
**SBG/SFG:** Group Digital & Technology

---

## DEMO SEQUENCE — 5 minutes total

Run in this exact order. Do not skip steps.

---

## TC-1 — L1 Quick Answer
**Time:** 1 minute
**Shows:** BAC answers instantly with regulation citation. No brief needed.

**Type exactly:**
```
Does PDPA 2024 apply to employee data stored in an HR system?
```

**Expected response:**
- Plain language answer, 2-3 paragraphs
- Cites PDPA 2010 + 2024 Amendment, Section 12A
- Labels source as BNM requirement
- Ends with: "Do you have a project brief you would like me to analyse?"

**What this proves to judges:**
BA gets a compliance answer in under 60 seconds. No manual PDF reading. No waiting for Group Compliance.

---

## TC-2 — L2 Full Compliance Analysis
**Time:** 3 minutes
**Shows:** BAC maps all regulations, generates full BRD package, produces official PRCA memo — all in one session.

**Step 1 — Paste brief:**
```
We are building RHB SavePlus — a digital savings app. Users submit MyKad and selfie to open an account. Transfers are allowed between RHB accounts.
```

**Expected:** Stage 1 Compliance Mapping Card appears — table showing all regulations with YES/NO/CONDITIONAL

**Step 2 — Type:**
```
YES
```
**Expected:** Stage 2 FR/NFR/OV tables appear — minimum 8 FR rows, 5 NFR categories

**Step 3 — Type:**
```
PF
```
**Expected:** Stage 3 Process Flow table appears — 8+ rows with compliance checkpoints

**Step 4 — Type:**
```
PRCA
```
**Expected:** Stage 5 PRCA Memorandum appears — 11 sections, Sections 1-5 and 8 pre-filled based on project brief

**What this proves to judges:**
One session. One brief. Full BRD package plus official PRCA memo. What used to take a BA 3-5 days now takes minutes.

---

## TC-3 — L3 No Brief (Starting from Zero)
**Time:** 1 minute
**Shows:** BAC guides a BA from zero to a structured project brief ready for compliance analysis.

**Type exactly:**
```
We want to build something for customer onboarding but we are not sure where to start.
```

**Expected:** BAC asks exactly 3 elicitation questions in one message:
1. What is the name of the system and what does it do?
2. Who are the users and what data will the system handle?
3. What transactions or integrations does the system support?

**Answer the 3 questions:**
```
1. RHB OnboardNow — digital account opening app
2. Retail customers, handles MyKad data and selfie images
3. Account creation, eKYC verification, JPN database integration
```

**Expected:** BAC synthesises a structured project brief and asks for confirmation

**Type:**
```
YES
```

**Expected:** Stage 1 Compliance Mapping Card fires automatically

**What this proves to judges:**
Even a junior BA with no brief can start a full compliance analysis. BAC meets them where they are.

---

## BACKUP — If live demo fails

Play the pre-recorded demo video. Under 1 minute. No voice-over. Shows TC-2 end to end.

---

## Q&A PREPARATION

**Q: How did you build this?**
Multi-agent orchestration in Microsoft Copilot Studio. BAC Orchestrator routes to 3 specialised child agents — Quick Answer Agent (L1, 11 KB files), BR Builder Agent (L3 elicitation, 3 KB files), Compliance Map Agent (L2/L3, all 31 KB files). Each agent has scoped KB so retrieval is accurate and fast.

**Q: What regulations does it cover?**
8 Malaysian banking regulations — BNM RMiT, PDPA 2024, Cyber Security Act 2024, BNM eKYC, AML/CFT, Open Finance Framework, FSA 2013, plus 3 RHB internal standards — Group AML/CFT Guidelines R13_GL248, Tech & Cyber Risk R07_GL298, PRCA Guideline R06_GL247. 31 KB files total, all status Ready.

**Q: How does it scale?**
BAC goes deeper into the BA job — not wider to other departments. Next: UAT Agent converts User Stories into test scripts. Gap Analyser compares BRD versions and flags new compliance obligations. Future: BA's end-to-end project co-pilot from idea to go-live to post-launch monitoring.

**Q: What is the business impact?**
50+ BAs in Group Digital. Each BA spends 16 hours per BRD on compliance work. 2 BRDs per month. 50 × 2 × 16 = 1,600 hours saved per month. Source: BA interview conducted during development.

**Q: Why BAC and not a generic compliance tool?**
BAC is built specifically for the BA job. It does not just answer compliance questions — it generates BRD-ready outputs in RHB's exact formats. FR tables in "shall" language. User Stories in RHB Template C Jira format. PRCA Memorandum in FGRIS 004/2017_v3. Everything copy-pasteable directly into the BA's BRD.

---

*BAC — Business Analyst CoPilot | Agents@RHB 2026 | Group Digital & Technology*
