# BAC Knowledge Base — Markdown Files

**For Business Analysts:** these are the 18 Markdown files that BAC actually reads every time you ask it a question. Open any file in Notepad, VS Code, or any text editor — no special software needed. Every rule BAC follows, every regulation clause it cites, and every table format it produces lives in one of these files.

> **Note:** These are copies. The live versions are stored inside `../botcomponents/` in Copilot Studio format. If you spot something that needs updating, tell the BAC team — do not edit these files directly, because your changes will not reach the deployed bot.

---

## Agent Logic Files (5)

These files control **how BAC thinks** — how it decides what you're asking and what format to reply in.

| File | What it does |
|---|---|
| [IntentAnalyser.md](IntentAnalyser.md) | The routing brain. Classifies every message into one of 9 categories (L1, L2, L3, Mid-Flow, Defend, Ambiguous, Session Reset, Out of Scope, Fallback). Read by the Orchestrator on every message. |
| [RegulationTriggerRules.md](RegulationTriggerRules.md) | The decision table for Stage 1. Tells BAC which regulations apply based on what your brief mentions. Also handles the RHB Internal Document Routing. |
| [BRDOutputFormats.md](BRDOutputFormats.md) | The format rules for Stage 2 outputs — FR, NFR, and Project Overview. Sets column shapes, minimum row counts, "shall" language rules, and the BNM/RHB source labelling. |
| [ProcessFlowFormat.md](ProcessFlowFormat.md) | The format rules for Stage 3 — the PRCA-format Process Analysis table. Locks the Responsible Party options and the compliance-checkpoint coverage rule. |
| [ComplianceQAGuide.md](ComplianceQAGuide.md) | The Q&A reference used by the Quick Answer Agent for L1 quick questions. Pre-answered common questions per regulation. |

---

## Output Format Files (3)

These files control **what the finished deliverables look like**.

| File | What it does |
|---|---|
| [UserStoriesFormat.md](UserStoriesFormat.md) | The RHB Template C Jira format for Stage 4 — Title, Priority, Description (As a / I want / So that), Business Rules, GIVEN/WHEN/THEN acceptance criteria, Dependencies, Assumptions, Traceability Matrix. |
| [PRCAMemoFormat.md](PRCAMemoFormat.md) | The FGRIS 004/2017_v3 memorandum template for Stage 5. All 11 sections. Marks which sections BAC fills automatically vs. which need the BA's input. |
| [PDFUploadGuide.md](PDFUploadGuide.md) | Rules for handling BA-uploaded documents. Any uploaded PDF is treated as an L2 project brief. |

---

## BNM Regulation Cheatsheets (7)

Distilled summaries of the 7 Malaysian banking regulations BAC knows. Each cheatsheet gives the key sections, effective dates, trigger conditions, and citation phrasing.

| File | Regulation | Effective |
|---|---|---|
| [CheatsheetRMiT.md](CheatsheetRMiT.md) | BNM Risk Management in Technology | 28 Nov 2025 |
| [CheatsheetPDPA.md](CheatsheetPDPA.md) | Personal Data Protection Act 2010 + 2024 Amendment | Phased Jan–Jun 2025 |
| [CheatsheetCSA.md](CheatsheetCSA.md) | Cyber Security Act 2024 | 26 Aug 2024 |
| [CheatsheeteKYC.md](CheatsheeteKYC.md) | BNM eKYC Policy | 15 Apr 2024 |
| [CheatsheetAMLCFT.md](CheatsheetAMLCFT.md) | BNM AML/CFT/CPF Policy | 5 Feb 2024 |
| [CheatsheetOpenFinance.md](CheatsheetOpenFinance.md) | BNM Open Finance Framework | — |
| [CheatsheetFSA.md](CheatsheetFSA.md) | Financial Services Act 2013 | 30 Jun 2013 |

---

## RHB Internal Standard Cheatsheets (3)

RHB's own internal guidelines. These often overlap with BNM regulations but may be stricter — where they are stricter, the RHB standard applies.

| File | Internal Document | Purpose |
|---|---|---|
| [CheatsheetRHBAMLCFT.md](CheatsheetRHBAMLCFT.md) | R13_GL248 Group AML/CFT/CPF Guidelines | How RHB implements BNM AML/CFT internally. |
| [CheatsheetRHBTechCyber.md](CheatsheetRHBTechCyber.md) | R07_GL298 Technology & Cyber Risk Guideline | Information Security controls (Section C.3) applied to every project. |
| [CheatsheetRHBPRCA.md](CheatsheetRHBPRCA.md) | R06_GL247 PRCA Guideline | The internal Process Risk & Control Assessment process. Read at Stage 5. |

---

## How to read these files

- **Start with `IntentAnalyser.md`** — it explains the whole routing model in one file.
- **Then `RegulationTriggerRules.md`** — this is where the compliance mapping decisions come from.
- **Then any cheatsheet** — pick a regulation you already know (e.g. PDPA) so you can judge whether the summary is accurate.
- **Then a format file** — `BRDOutputFormats.md` shows why every FR row looks the way it does.

If you're new to how these fit together, read the **BAC Technical Guidebook** PDF first — it's the plain-English tour.

---

## Companion documents

- 📘 [BAC_BA_Guidebook.pdf](../BAC_BA_Guidebook.pdf) — how to *use* BAC
- 📗 [BAC_Technical_Guidebook.pdf](../BAC_Technical_Guidebook.pdf) — how BAC *works*
- 🛠 [ErrorHandlingReview.md](ErrorHandlingReview.md) — every path where BAC can fail, what it tells you when it does, and the fixes not yet applied to the live bot. Read this before trusting an output that came back short or empty.

---

## Two flags, and why the difference matters

| Flag in a BAC output | Means | What you do |
|---|---|---|
| `NEEDS VERIFICATION` | BAC read the source; the clause or its application needs a human judgement | Proceed, confirm the flagged point with Group Compliance before submission |
| `KB SOURCE UNAVAILABLE` | BAC could not read the source at all — output is incomplete | Do not submit. Report the source to the BAC team, escalate the compliance point to Group Compliance |

Silence is not a finding. If BAC returns nothing, or a table shorter than its stated minimum, that is a failure — not a project with fewer obligations.

---

*BAC — Business Analyst CoPilot · Built for RHB Group Digital & Technology · Agents@RHB 2026*
