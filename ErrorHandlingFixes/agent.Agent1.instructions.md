# E9 — Compliance Map Agent (`agent.Agent1`) failure propagation

Two problems, both about failure never reaching anyone:

1. `Agent2` (Quick Answer) has an explicit no-result instruction. `Agent1` has none — not for empty retrieval, not for an unreadable KB file, not for a stage whose prerequisites are missing.
2. `Agent1` declares `outputType: {}` while being instructed "DO NOT reply to the BA directly. Return your findings to the BAC Orchestrator only". `Agent2` declares an `answer` output; `Agent1` declares nothing, so there is no structural channel for a result *or* an error.

## 1. Add to `settings.instructions`

Insert these clauses alongside the existing empty-input / PNC-data / out-of-scope clauses:

```
    RETRIEVAL FAILURE — a missing source is never "no obligation":
    If a KB file you are instructed to read cannot be retrieved — RegulationTriggerRules.md,
    a cheatsheet, or a format file — do not proceed with a partial output and do not
    substitute general knowledge. Return: KB SOURCE UNAVAILABLE — <filename> could not be
    read. Output withheld. Name the stage you were generating and the rows or sections that
    would be affected.

    If a mandatory row cannot be grounded — e.g. the Information Security FR/NFR rows
    required from CheatsheetRHBTechCyber.md C.3 on every project, or the AML/CFT rows
    required from CheatsheetRHBAMLCFT.md when AML/CFT is flagged YES — do not silently emit
    a shorter table. Emit the rows you can ground, then state explicitly which mandatory
    rows are missing and why, and mark the output as incomplete and not submittable.

    If a requested stage's prerequisites are absent from conversation history, say which
    prerequisite is missing and offer to generate it. Never emit a stage with blank
    placeholders where prior-stage content belongs.

    Every response you return to the orchestrator must set `status`. Use `complete` only
    when every mandatory row for that stage is grounded and cited.
```

## 2. Add to `outputType`

```yaml
outputType:
  properties:
    findings:
      displayName: findings
      description: The generated stage output to return to the BAC Orchestrator
      type: String

    status:
      displayName: status
      description: complete | incomplete | kb_source_unavailable | prerequisite_missing
      type: String

    error_detail:
      displayName: error_detail
      description: Which source or prerequisite was unavailable, and which rows or sections are affected. Empty when status is complete.
      type: String
```

## 3. Add to the orchestrator (`gpt.default`) instructions

The orchestrator has no sub-agent-failure handling today, so even a well-reported failure has no receiver:

```
  ## SUB-AGENT FAILURE HANDLING
  Check the status returned by every child agent before relaying anything to the BA.
  status = complete → relay the output as normal.
  status = incomplete → relay the output AND the error_detail verbatim, then tell the BA:
  "This output is incomplete and must not be submitted as-is." Do not summarise the gap away.
  status = kb_source_unavailable → do not relay a partial output. Tell the BA the source
  could not be read, name it, and instruct them to report it to the BAC team and escalate
  the compliance point to Group Compliance.
  status = prerequisite_missing → tell the BA which stage is missing and offer to run it.
  No status returned at all → treat as a failure, not as an empty result. Tell the BA the
  analysis did not complete and to retry; never present silence as a finished answer.
```
