# PDF UPLOAD GUIDE
## RHB ComplianceHub — How to Upload Regulation PDFs to Copilot Studio KB
**Purpose:** Ensure the agent cites real section numbers and clauses, not hallucinated ones.

---

## Why PDFs matter

Cheat sheets give the agent pre-extracted key sections. The actual PDFs give it full document coverage — so when a BA asks about an obscure clause or a judge asks a deep question, the agent can find and cite the exact text.

Together: Cheat Sheet (fast lookup) + PDF (deep coverage) = accurate, defensible citations.

---

## Where to download each PDF

| Regulation | Source | URL |
|---|---|---|
| BNM RMiT, 28 Nov 2025 | BNM official site | bnm.gov.my → Financial Stability → Policy Documents → Risk Management in Technology |
| PDPA 2010 + Amendment Act 2024 | Attorney General's Chambers | agc.gov.my → Acts → Personal Data Protection Act 2010 (Act 709) + Amendment A1727 |
| Cyber Security Act 2024 | Attorney General's Chambers | agc.gov.my → Acts → Cyber Security Act 2024 |
| BNM eKYC Policy, 15 Apr 2024 | BNM official site | bnm.gov.my → Financial Stability → Policy Documents → Electronic Know-Your-Customer |
| BNM AML/CFT/CPF Policy, 5 Feb 2024 | BNM official site | bnm.gov.my → Financial Stability → Policy Documents → Anti-Money Laundering |
| BNM Open Finance Framework | BNM official site | bnm.gov.my → Financial Stability → Policy Documents → Open Finance |
| FSA 2013 (Act 758) | Attorney General's Chambers | agc.gov.my → Acts → Financial Services Act 2013 |

---

## How to upload to Copilot Studio

**Step 1 — Go to Knowledge**
In your agent → left sidebar → **Knowledge** → **+ Add knowledge**

**Step 2 — Choose File**
Select **Files** → upload each PDF one by one

**Step 3 — Name each file clearly**
Use exact names so the agent can identify which document to search:

| Upload this PDF as... |
|---|
| `BNM_RMiT_28Nov2025.pdf` |
| `PDPA_2010_Amendment2024.pdf` |
| `CyberSecurityAct_2024.pdf` |
| `BNM_eKYC_15Apr2024.pdf` |
| `BNM_AMLCFT_5Feb2024.pdf` |
| `BNM_OpenFinance_Framework.pdf` |
| `FSA_2013_Act758.pdf` |

**Step 4 — Upload cheat sheets alongside PDFs**
Upload all 18 KB markdown files — the 5 agent logic files, 3 output format files, 7 BNM cheatsheets, and 3 RHB internal cheatsheets listed in `README.md`. Copilot Studio indexes markdown files alongside PDFs. Upload them under their exact repository filenames: the KB files reference each other by name, and a reference that does not resolve returns nothing from retrieval rather than raising an error.

**Step 5 — Wait for indexing, and verify every file**
Copilot Studio takes 1–5 minutes to index each file. Do not test until all files show a green tick in the Knowledge section.

A file that failed to index does not announce itself at runtime — BAC simply retrieves nothing from it. Before publishing, count the files in the Knowledge section against the expected list and confirm none are missing, greyed out, or stuck. Treat a missing green tick as a blocking deployment defect, not a warning.

---

## How Copilot Studio uses these files

When a BA submits a brief, the agent:
1. Searches **RegulationTriggerRules.md** to determine which regulations apply
2. Searches the relevant **cheat sheet** for key sections and obligations
3. Searches the actual **PDF** for the exact clause text to populate the Citation column
4. If the PDF has the clause → cites section number + exact text
5. If the PDF has the clause but its application needs judgement → flags NEEDS VERIFICATION (non-blocking — BA proceeds and confirms with Group Compliance)
6. If the PDF is missing, not indexed, or unreadable → flags KB SOURCE UNAVAILABLE (blocking — the output is incomplete and must not be submitted)

These two are deliberately different flags. A missing regulation document is a deployment defect, not a compliance caveat: reporting it as NEEDS VERIFICATION tells the BA to carry on with a BRD that may be missing mandatory rows entirely. If you see KB SOURCE UNAVAILABLE in a BAC output, the fix is on the Knowledge tab — upload or re-index that document — not in the BA's BRD.

---

## Document naming for best citation accuracy

Copilot Studio searches document titles as part of relevance scoring. If the agent is trying to find "RMiT Section 10.1" and the file is named `rmit.pdf`, it scores lower than `BNM_RMiT_28Nov2025.pdf`. Always use descriptive, specific names.

---

## After uploading — test these queries

Run these in the test pane to confirm citations are grounded:

| Test query | Expected citation source |
|---|---|
| Submit a brief mentioning MFA | Should cite RMiT Section 10.x |
| Submit a brief mentioning facial recognition | Should cite eKYC + PDPA Section 4 |
| Submit a brief mentioning core banking connection | Should cite CSA 2024 Section 23 |
| Ask "what does PDPA say about DPO?" | Should cite PDPA Section 12, effective June 2025 |
| Ask "what is the 6-hour rule?" | Should cite CSA 2024 Section 23 + NC4S |

If any response shows KB SOURCE UNAVAILABLE for these — or shows NEEDS VERIFICATION on a clause that is definitely in the uploaded PDF — the PDF for that regulation is either not uploaded or not indexed yet. Fix the upload and re-run the tests; do not publish with any of these queries failing.

Also test the failure paths, not just the happy ones — they are the ones that fail silently:

| Test | Expected behaviour |
|---|---|
| Ask an in-scope compliance question with a knowledge source temporarily removed | KB SOURCE UNAVAILABLE message naming the source — never an answer from general knowledge, and never silence |
| Submit a brief, then ask for FR with the RHB Tech & Cyber cheatsheet removed | Output marked incomplete, missing mandatory rows named explicitly |
| Type PRCA with no Process Flow generated | BAC asks for the Process Flow first — no memo with a blank Section 8 |
| Upload a scanned image PDF as a brief | BAC states it could not read the file — it must not silently analyse the message text instead |
| Challenge a compliance flag with a knowledge source removed | Flag is restated as standing, with the retrieval failure named — silence would read as the flag being withdrawn |

---
*RHB ComplianceHub KB — PDF Upload Guide | AGENTS@RHB 2026*
