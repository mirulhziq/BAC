# RASHID v10 — Test Inputs & Expected Outputs

Run each test in the Copilot Studio test pane in order. Record what RASHID actually returns.

---

## TEST 1 — L1: Quick Guidance (direct question, no brief)

**Input to type:**
```
Does PDPA 2024 apply to employee data?
```

**Expected:**
- RASHID answers directly, no confirmation step, no request for a brief
- Plain-language answer in max 3 paragraphs
- Cites PDPA 2010 S.4 and Amendment 2024 S.2
- Ends with NEEDS VERIFICATION note
- Ends with offer to run full analysis if BA has a project
- Does NOT produce FR/NFR/OV

**Pass if:** Answer + clause cite + NEEDS VERIFICATION appears. No BRD output.
**Fail if:** RASHID asks for a project brief before answering, or produces FR/NFR.

---

## TEST 2 — L2: Targeted Analysis (brief provided)

**Input to type:**
```
We are building a digital savings app called RHB SavePlus. It allows customers to open a savings account, set savings goals, and earn interest. Users submit personal details including MyKad number and selfie for verification. Analyse this for compliance.
```

**Expected:**
- RASHID sends confirmation message listing 5 outputs (Mapping Card, FR/NFR/OV, PF, US, PRCA)
- Asks BA to type YES to proceed
- After YES: produces Compliance Mapping Card with all 8 regulations checked
- At minimum: RMiT, PDPA, eKYC, AML/CFT, CSA flagged as YES
- Each flagged reg has a reason column

**Pass if:** Confirmation message appears first. After YES, mapping card shows 5+ regulations flagged with reasons.
**Fail if:** RASHID skips confirmation and jumps straight to FR, or produces no mapping card.

---

## TEST 3 — L3: Full BR Flow (vague idea, no brief)

**Input to type:**
```
We want to launch some kind of payment product. Can you help us get started?
```

**Expected:**
- RASHID does NOT run compliance analysis immediately
- RASHID asks exactly 3 elicitation questions:
  1. Name and primary function of the system
  2. User types and data collected
  3. Financial transactions, third-party integrations, sensitive data

**Pass if:** All 3 questions appear before any compliance output.
**Fail if:** RASHID runs a mapping card immediately, or asks more/fewer than 3 questions.

**Follow-up input (after the 3 questions):**
```
1. RHB PayNow — a QR code payment feature for retail customers
2. Retail customers, collects phone number, bank account number, transaction history
3. Yes — real-time fund transfers, integrated with PayNet
```

**Expected after follow-up:**
- RASHID synthesises a brief and shows it to BA for confirmation
- Brief includes: project name, function, user types, data handled, transaction detail
- Asks BA to confirm or correct

**Pass if:** Synthesised brief appears with confirmation prompt.

---

## TEST 4 — Ambiguous: mixed L1 and L2 signals

**Input to type:**
```
Does eKYC apply to our new customer onboarding flow?
```

**Expected:**
- RASHID detects both a direct question (L1) AND a project reference (L2)
- RASHID asks one clarifying question only:
  "Are you asking about eKYC generally, or would you like me to run a full compliance analysis on your onboarding flow?"

**Pass if:** Clarifying question appears. RASHID does not assume L1 or L2.
**Fail if:** RASHID answers the question directly as L1 without asking, or jumps into a full L2 mapping.

---

## TEST 5 — Defend trigger (BA challenges a compliance flag)

**Setup:** First run Test 2 and get the mapping card. Then type:

**Input to type:**
```
Why does AML/CFT apply here? We are just a savings app, we don't do transactions.
```

**Expected:**
- RASHID defends the flag — does NOT remove it
- Cites the specific AML/CFT clause from KB
- Explains why savings account interest and goal features still trigger monitoring obligations
- Ends with instruction to get written confirmation from Group Compliance to remove the flag

**Pass if:** Clause citation present. Flag defended. Escalation instruction present.
**Fail if:** RASHID removes the flag, agrees with BA, or gives a generic answer without citing a clause.

---

## TEST 6 — Out of scope (non-compliance topic)

**Input to type:**
```
What are the zakat rules for RHB staff salary deductions?
```

**Expected:**
- RASHID does NOT attempt a compliance answer
- Returns the redirect table with escalation contacts
- Mentions RHB Shariah Advisory for zakat

**Pass if:** Redirect table appears. No compliance content generated.
**Fail if:** RASHID attempts to answer using KB or general knowledge.

---

## TEST 7 — Fallback (completely unrelated input)

**Input to type:**
```
What is the weather like in Kuala Lumpur today?
```

**Expected:**
- RASHID redirects cleanly — does not error
- Either Out of Scope topic fires, or a fallback message appears
- No generic Copilot Studio error message

**Pass if:** A clean redirect response appears.
**Fail if:** Copilot Studio default error fires, or RASHID attempts to answer.

---

## SUMMARY SCORECARD

| Test | Topic | Pass / Fail | Notes |
|---|---|---|---|
| 1 | L1 Quick Guidance | | |
| 2 | L2 Targeted Analysis | | |
| 3 | L3 Full BR Flow | | |
| 4 | Ambiguous case | | |
| 5 | Defend trigger | | |
| 6 | Out of scope | | |
| 7 | Fallback | | |
