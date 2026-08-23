# ERROR HANDLING FIXES
## Copilot Studio topic YAML — ready to apply

These files are the corrected versions of the topics reviewed in [ErrorHandlingReview.md](../ErrorHandlingReview.md). They are held here as plain YAML because the live components are authored in Copilot Studio and shipped in `RHBBusinessAnalystCoPilotBAC_1_0_0_1.zip` — a binary artefact that should not be hand-repacked.

**How to apply:** open the agent in Copilot Studio → **Topics** → the topic → `...` → **Open code editor** → replace the YAML with the file below → **Save** → **Publish**.

| File | Topic | Finding |
|---|---|---|
| `topic.Search.yaml` | Search | E1 — full replacement |
| `knowledge-topic-result-guard.yaml` | ComplianceAnalysis, QuickComplianceQA, DefendTrigger | E2 — insert the block after each `SearchAndSummarizeContent` |
| `topic.Escalate.yaml` | Escalate | E3 — full replacement of the `actions:` block |
| `topic.OnError.yaml` | OnError | E4 — full replacement |
| `topic.ConversationStart.condition.yaml` | ConversationStart | E5 — replace the trailing `ConditionGroup` |
| `topic.Signin.yaml` | Signin | E6 — full replacement |
| `agent.Agent1.instructions.md` | Compliance Map Agent | E9 — instruction and `outputType` additions |

**Before publishing:** run each changed path in the test pane with knowledge disabled (Settings → Generative AI → temporarily remove a knowledge source) to confirm the no-result branch actually fires. A silent-failure fix that is never exercised is indistinguishable from the bug it replaces.

Variable and property names (`System.Error.Code`, `System.FallbackCount`, `System.SignInReason`, `System.User.DisplayName`) follow the conventions already used in the shipped topics; confirm each resolves in the code editor before publishing, since availability differs by channel.
