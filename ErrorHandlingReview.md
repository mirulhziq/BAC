# ERROR HANDLING REVIEW
## BAC — Business Analyst CoPilot
**Scope:** every failure path in the deployed solution (`RHBBusinessAnalystCoPilotBAC_1_0_0_1.zip` → `botcomponents/`) and in the KB instruction files that define BAC's behaviour when something goes wrong.
**Question asked:** where does BAC swallow an error, or fail without telling the BA (or the orchestrator) that it failed?

Severity meaning:
- **High** — the BA can receive a wrong or empty answer and not know it. In a compliance tool this is the worst class of defect: a missing regulation row looks identical to a regulation that does not apply.
- **Medium** — the BA is told something went wrong but cannot recover, or context is lost silently.
- **Low** — hygiene; misleading documentation.

---

## Findings

| ID | Severity | Component | Failure that is swallowed |
|---|---|---|---|
| E1 | High | `topic.Search` | Empty search result produces no reply at all |
| E2 | High | `topic.ComplianceAnalysis`, `topic.QuickComplianceQA`, `topic.DefendTrigger` | Search result never captured or checked — an ungrounded/empty answer ends the turn silently |
| E3 | High | `topic.Escalate` | Terminal escalation path is an unconfigured placeholder — repeated failures never reach a human |
| E4 | Medium | `topic.OnError` | Error is reported, then all dialogs are cancelled without telling the BA what was lost or how to resume; conversation variables survive |
| E5 | Medium | `topic.ConversationStart` | An unrecognised or blank Adaptive Card submit is silently routed into Compliance Analysis |
| E6 | Medium | `topic.Signin` | Only `SignInRequired` is handled; a failed sign-in falls through with no message |
| E7 | High | `RegulationTriggerRules.md` | Routes to KB filenames that do not exist — retrieval miss silently drops mandatory RHB internal rows |
| E8 | High | `PDFUploadGuide.md`, `ComplianceQAGuide.md` | An un-indexed / missing KB source is reported as `NEEDS VERIFICATION`, i.e. an infrastructure failure is downgraded to a routine content caveat the BA is told to proceed past |
| E9 | Medium | `agent.Agent1` (Compliance Map Agent) | No retrieval-failure path and no declared output — a failed sub-agent returns nothing to the orchestrator, which has no handler for that |
| E10 | Medium | `BRDOutputFormats.md` | Mandatory-row rules have no failure path — if the cited cheatsheet cannot be read, the rows are simply absent |
| E11 | Medium | `PRCAMemoFormat.md` | Sections sourced from Stage 1/Stage 3 have no rule for those stages being absent — memo is emitted with silent blanks |
| E12 | Low | `PDFUploadGuide.md` | Instructs BAs to upload `KB_00`–`KB_09` / `KB_Cheatsheet_01`–`07`, filenames that no longer exist |
| E13 | Low | `MD files/` | Duplicate, diverged copies of the KB files — a fix applied to one copy is invisible in the other |

---

## Detail and fix

### E1 — `topic.Search` drops the no-answer case

```yaml
- kind: SearchAndSummarizeContent
  variable: Topic.Answer
- kind: ConditionGroup
  conditions:
    - condition: =!IsBlank(Topic.Answer)
      actions: [EndDialog]        # <- no elseActions
```

When the search returns nothing the topic ends having sent no activity: the BA sees their message accepted and nothing come back. Because this topic is `OnUnknownIntent` with `priority: -1` it is the last-resort path, so this is exactly the case that must speak.

**Fix:** `ErrorHandlingFixes/topic.Search.yaml` — adds `elseActions` that tell the BA no grounded answer was found and hands over to `topic.Fallback`.

### E2 — knowledge topics never inspect their own result

`ComplianceAnalysis`, `QuickComplianceQA` and `DefendTrigger` all call `SearchAndSummarizeContent` with no `variable:` and no condition after it. Three consequences:

1. A blank summarisation ends the turn with only the latency message ("Analysing your compliance brief…") ever shown.
2. `DefendTrigger` is the worst case: a BA challenges a compliance flag, retrieval fails, BAC says nothing — which reads as the flag being withdrawn.
3. Nothing is logged, so the failure is invisible in telemetry too.

**Fix:** `ErrorHandlingFixes/knowledge-topic-result-guard.yaml` — capture the result, and on blank send an explicit `KB SOURCE UNAVAILABLE` message that names the Group Compliance escalation, plus `LogCustomTelemetryEvent` so the miss is measurable. Apply the same block to all three topics.

### E3 — escalation is a dead end

```yaml
activity: |-
  Escalating to a representative is not currently configured for this agent, however this is
  where the agent could provide information about how to get in touch with someone another way.
```

This is still the shipped template text, and it is the terminus of two error paths — `topic.Fallback` after `System.FallbackCount >= 3`, and `topic.EndofConversation` when the BA says the answer did not help and declines to retry. So the only two paths that exist for "BAC could not help" end in a message that helps nobody.

**Fix:** `ErrorHandlingFixes/topic.Escalate.yaml` — replaces the placeholder with the routing table already used by `topic.OutofScope_KTG` (Group Compliance, Group Non-Financial Risk Management for PRCA, etc.), keeps `conversationOutcome: Escalated` for reporting, and logs an `EscalationRaised` telemetry event.

### E4 — `OnError` cancels state silently

The topic reports the error correctly (including test-mode detail and telemetry), then runs `CancelAllDialogs`. Two gaps:

- The BA is not told that the in-flight analysis was abandoned or how to resume, so a Stage 3 generation that died mid-way looks like BAC just stopped talking.
- `ClearAllVariables` is never called, so conversation-scoped variables from the abandoned stage persist and the next request can be answered against half-built state.

**Fix:** `ErrorHandlingFixes/topic.OnError.yaml` — adds the recovery instruction, clears conversation-scoped variables, and adds `System.LastMessageId` / topic context to the telemetry properties.

### E5 — a failed card submit is misrouted

`ConversationStart`'s `elseActions` begin `ComplianceAnalysis` for any `Topic.userChoice` that is not one of the four chips — including blank, which is what an interrupted or timed-out Adaptive Card submit produces. A failed interaction becomes a silent, wrong route.

**Fix:** `ErrorHandlingFixes/topic.ConversationStart.condition.yaml` — blank goes to `topic.Fallback` (which re-presents the chips); non-blank free text still routes to `ComplianceAnalysis`.

### E6 — sign-in failure is not handled

`topic.Signin` messages the BA only when `System.SignInReason = SignInReason.SignInRequired`, then runs `OAuthInput` with no check afterwards. Any other reason, or a cancelled/failed login, leaves the BA with no explanation.

**Fix:** `ErrorHandlingFixes/topic.Signin.yaml` — an `elseActions` message for the other sign-in reasons, and a post-`OAuthInput` check that reports the failure and escalates instead of continuing unauthenticated.

### E7 — broken KB filenames in the trigger rules

`RegulationTriggerRules.md` routes to `CheatsheetRHB_TechCyber.md` and `CheatsheetRHB_AMLCFT.md`. The files are `CheatsheetRHBTechCyber.md` and `CheatsheetRHBAMLCFT.md` — no underscore. `gpt.default` and `Agent1` use the correct names, so the two sets of instructions disagree, and the wrong one sits in the file that is read *first*, before Stage 1.

This is the highest-value finding, because the failure mode is invisible: retrieval for a non-existent filename returns nothing, and both `BRDOutputFormats.md` and `Agent1` require RHB internal rows on **every** project. A silent miss produces a BRD that looks complete and is missing its RHB internal standard rows.

**Fix:** filenames corrected in `RegulationTriggerRules.md`, plus an explicit rule that an unreadable routed source is reported as `KB SOURCE UNAVAILABLE` rather than omitted.

### E8 — `NEEDS VERIFICATION` is overloaded

`ComplianceQAGuide.md` defines `NEEDS VERIFICATION` as non-blocking: "It does not block the BA from continuing their work." `PDFUploadGuide.md` then reuses the same flag for a completely different condition: "If the PDF doesn't have it **or isn't uploaded** → writes NEEDS VERIFICATION."

So "this clause needs a human interpretation" and "the regulation document is not in the knowledge base" produce an identical, explicitly non-blocking signal. A BA cannot tell an incomplete deployment from a routine caveat.

**Fix:** a second, blocking flag `KB SOURCE UNAVAILABLE` is defined and applied consistently across `IntentAnalyser.md`, `ComplianceQAGuide.md`, `BRDOutputFormats.md`, `ProcessFlowFormat.md`, `PRCAMemoFormat.md` and `PDFUploadGuide.md`. Rule: `NEEDS VERIFICATION` = source found, judgement needed, BA may proceed. `KB SOURCE UNAVAILABLE` = source could not be read, output is incomplete, BA must not submit and the BAC team must be told.

### E9 — Compliance Map Agent cannot report failure

`Agent2` (Quick Answer) has the right instruction:

> If no relevant answer is found in the knowledge base, respond: I could not find a precise answer in my knowledge base…

`Agent1` (Compliance Map) has no equivalent for any of: empty retrieval, an unreadable KB file, or a requested stage whose prerequisites are missing. It is also instructed "DO NOT reply to the BA directly. Return your findings to the BAC Orchestrator only" while declaring `outputType: {}` — no output property at all, where `Agent2` declares `answer`. There is therefore no structural channel for either a result or an error, and the orchestrator (`gpt.default`) has no sub-agent-failure handling to receive one.

**Fix:** proposed instruction and `outputType` additions in `ErrorHandlingFixes/agent.Agent1.instructions.md`, and a sub-agent-failure clause for `gpt.default`. Both need to be applied in Copilot Studio — see the caveat below.

### E10 / E11 — mandatory content with no failure path

`BRDOutputFormats.md` requires ≥2 FR rows and ≥1 NFR row grounded in `CheatsheetRHBTechCyber.md` C.3 on every project, and `PRCAMemoFormat.md` fills Sections 5 and 8 from Stage 1 and Stage 3. Neither says what to do when the source or the prior stage is absent, so the deterministic result is a shorter table or an empty section — an omission that no downstream reader can detect. `ProcessFlowFormat.md` and `UserStoriesFormat.md` already do this correctly and were used as the model for the wording.

**Fix:** explicit stop-and-report rules added to both files.

---

## What is NOT changed here, and why

The solution `.zip` is a binary artefact and the live components are authored in Copilot Studio, so the topic YAML in `ErrorHandlingFixes/` is provided as reviewable text to be applied through Copilot Studio's code editor per topic, not by repacking the zip. Nothing in this PR alters the deployed bot on its own.

The KB markdown at the repo root is, per `README.md`, a copy of the live components — those edits also need to be mirrored into Copilot Studio to take effect. `MD files/` (E13) holds older diverged snapshots and was deliberately left untouched to avoid implying two sources of truth; it should be deleted or clearly marked as an archive.

## Suggested order of application

1. E7 — one-line filename fix, silently drops mandatory rows today.
2. E2 and E1 — the two paths that can answer a compliance question with nothing.
3. E3 — give the terminal failure path a real destination.
4. E8, E10, E11 — flag semantics and stop-and-report rules.
5. E4, E5, E6, E9 — recovery and propagation hygiene.

---
*BAC KB — Error Handling Review | AGENTS@RHB 2026*
