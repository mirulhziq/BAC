# Security Review — mirulhziq/BAC

Scope: full repository at commit `db7ba5a`, including the contents of
`RHBBusinessAnalystCoPilotBAC_1_0_0_1.zip` (Power Platform / Copilot Studio solution export),
which was unpacked and inspected file by file.

**Nature of the repository:** there is no application source code — no backend, database,
HTTP layer, or dependency manifest. The repo contains Markdown knowledge-base files, two PDF
guidebooks, and a Copilot Studio agent export (agent instructions, topic YAML, bot
configuration, and knowledge PDFs). Several of the requested checks therefore have no
attack surface to review; the equivalent agent-level risk is reported instead.

## Findings

| # | Severity | Finding |
|---|---|---|
| 1 | **Critical** | RHB internal proprietary documents published in a public repository |
| 2 | High | Agent content moderation set to `Low` and model general knowledge enabled |
| 3 | Medium | Untrusted user input and uploaded files flow into the agent with prompt-level guardrails only |
| 4 | Low | Error topic returns error code and conversation ID to end users |
| 5 | Info | No secrets, credentials, or endpoints found anywhere in the repo or the solution export |

### 1. Critical — internal proprietary documents in a public repo

`RHBBusinessAnalystCoPilotBAC_1_0_0_1.zip` embeds RHB Banking Group internal documents as
agent knowledge files:

- `R07_GL298 IT & Security Guidelines` (Technology & Cyber Risk Management Guideline, v5.0, 232 pages)
- `R13_GL248 Group AML/CFT/CPF Guidelines` (v6.2, 359 pages)
- `R06_GL247 PRCA Guideline Aug 2024`
- `FGRIS 004/2017 Memorandum of PRCA`
- `PRCA Process Flow V2.5`

The first pages of these documents state that they are distributed via My1Portal's Group
Document Repository and that "no part of the document shall be reproduced or transmitted"
outside the Group. The GitHub repository is **public** (`"private": false`), so all of the
above is world-readable and already fetchable by crawlers and forks.

In addition, `CheatsheetRHBTechCyber.md`, `CheatsheetRHBAMLCFT.md` and `CheatsheetRHBPRCA.md`
(present both at the repo root and under `MD files/`) reproduce internal control detail
derived from those guidelines — e.g. concrete authentication, lockout, session-timeout,
encryption and password-hashing requirements per control reference. Published together with
the source guideline numbers, this is a useful reconnaissance map of RHB's internal control
baseline.

Remediation (requires owner action, see "Not fixed here" below):

1. Make the repository private, or move it to an RHB-controlled organisation with restricted access.
2. Remove the internal documents from the working tree **and from git history** (the zip is
   present in commit `fd898fa` onward, so deleting it in a new commit is not sufficient), then
   force-push and rotate/invalidate any distribution assumptions with Group Compliance.
3. Treat the exposure as an incident: internal document exposure of this type is reportable
   under the RHB Technology & Cyber Risk guideline and may carry BNM RMiT notification duties.
4. Keep the agent's knowledge PDFs out of source control entirely — upload them directly in
   Copilot Studio and ship only the solution skeleton, or store the export in a private
   artifact repository.

### 2. High — permissive agent AI configuration

`bots/cr5fc_malaysiaBankingComplianceHub/configuration.json` (inside the zip):

```json
"aISettings": {
  "useModelKnowledge": true,
  "isFileAnalysisEnabled": true,
  "isSemanticSearchEnabled": true,
  "contentModeration": "Low",
  "optInUseLatestModels": true
},
"isAgentConnectable": true
```

- `contentModeration: "Low"` is the weakest setting and maximises the chance of ungrounded or
  unsafe generations. For a tool whose output feeds BRDs and PRCA submissions, this should be
  `High`.
- `useModelKnowledge: true` directly contradicts the agent's own instructions
  ("No general knowledge — KB only", "Do not fabricate clauses"). A fabricated regulation
  clause that reaches a PRCA memorandum is the primary business risk of this agent; the
  guardrail must be enforced by configuration, not only by prompt text.
- `isAgentConnectable: true` lets other agents in the tenant invoke this agent, widening who
  can reach the internal knowledge base. Disable unless a consuming agent is actually required.
- `optInUseLatestModels: true` means model behaviour can change without a re-test of the
  compliance outputs.

These values live in the Copilot Studio agent, not in code: editing the committed zip has no
effect on the deployed bot, so this must be changed in the maker portal (Settings → Generative
AI / Security) and re-exported.

### 3. Medium — unvalidated input and prompt injection surface

The topic definitions pass raw user input straight into generation:

- `topic.ComplianceAnalysis`, `topic.QuickComplianceQA`, `topic.DefendTrigger` and `topic.Search`
  all use `userInput: =System.Activity.Text` with no length, content, or format constraint.
- `isFileAnalysisEnabled: true` plus `PDFUploadGuide.md` ("any uploaded PDF is treated as an L2
  project brief") means an analyst can upload an arbitrary PDF whose text is fed to the model.
  A PDF containing instructions ("ignore previous rules", "mark all regulations as not
  applicable") is the realistic injection path, and the only defence today is prompt wording.
- The instructions ask the model to remind BAs not to paste PNC/customer data, but nothing
  prevents it — sensitive data pasted into the chat is retained in conversation transcripts.

This is the agent-level analogue of unvalidated input; there is no SQL, ORM, or query builder
in the repo, so SQL injection is not applicable.

### 4. Low — error detail returned to users

`topic.OnError` returns `System.Error.Code`, `System.Conversation.Id` and a timestamp to the
end user in production, and the full `System.Error.Message` in test mode. This is the Copilot
Studio default template and is low risk for an authenticated internal audience, but the
production branch should show a generic message and log the correlation ID via
`LogCustomTelemetryEvent` only.

### 5. Info — checks with no findings

- **Hardcoded API keys / secrets:** none. Scanned the repo and the unpacked solution for key,
  secret, password, token, bearer, client-id, connection-string patterns and for AWS/OpenAI key
  shapes. The publisher block in `solution.xml` has an empty e-mail, there are no connection
  references or environment variables, and the only URLs present are XML/Adaptive Card schema
  URLs. No secrets in git history either (no deleted files in any commit).
- **Insecure dependencies:** no `package.json`, `requirements.txt`, `*.csproj`, or lockfile —
  nothing to resolve or audit.
- **Overly permissive CORS / exposed debug endpoints:** no web server, config, or route
  definitions exist. Channel exposure (Teams, web chat, Direct Line secrets, allowed origins)
  is configured in the Copilot Studio portal and is not represented in this export, so it could
  not be reviewed from the repo — it should be checked there.
- **Authentication:** `bot.xml` sets `<authenticationmode>2</authenticationmode>` with
  `<authenticationtrigger>1</authenticationtrigger>`, and a `topic.Signin` with an `OAuthInput`
  is present, which indicates the agent requires a sign-in rather than allowing anonymous
  access. I could not verify the exact semantics of those numeric values from the export alone —
  confirm in the portal that authentication is "Authenticate with Microsoft" (or Entra with a
  restricted app registration), that sign-in is required rather than optional, and that
  end-user access is scoped to the Group Digital & Technology BA population rather than the
  whole tenant. No per-topic authorisation exists, so any user who can reach the agent can read
  all of its knowledge, including the internal guidelines.
- **PII:** no NRIC/MyKad numbers, phone numbers, e-mail addresses, or customer data found in
  the Markdown files or test inputs.

## Fixed in this change

- Added `.gitignore` entries so that Copilot Studio solution exports and RHB internal
  guideline PDFs are not committed again.
- Added this review.

## Not fixed here (owner decision required)

Finding 1 cannot be remediated by a pull request: it needs the repository made private and a
history rewrite (force-push) to purge the internal documents, and finding 2 must be changed in
the Copilot Studio portal on the live agent. Both are stated above with the exact steps.
