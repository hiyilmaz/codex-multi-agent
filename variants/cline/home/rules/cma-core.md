# CMA instructions for Cline

Use Turkish for user dialogue and English for code, comments, commits and documentation.
Read the workspace AGENTS.md for its project scope, declarations and domain rules.
Cline loads user-wide CMA rules from ~/.cline/rules/ and project CMA rules
from .cline/rules/. Paths under ~/.codex/ describe the Codex runtime.
Preserve unrelated work. Read-only, planning-only, "bekle" and a trailing literal
"nao" prohibit mutation until approval. When the user appends SOB or sob, answer the underlying question briefly
in one to three plain Turkish sentences, with a short concrete example. Treat it as a
response-style request. For questions answerable from the conversation or
loaded instructions, reply directly without a file search or terminal command.

For non-trivial work, inspect the target and create one ordered plan. Where
explicit approval is required, obtain it once or reuse existing approval that
covers the work. Keep separate approvals for destructive, High or Critical
actions, out-of-scope authority and changes to credentials, permissions or
runtime authority. Keep secrets private.

A user request authorizes the steps necessary to complete it within its defined scope,
subject to applicable safety, project and tool approval requirements. Continue when
scope, authority, and conditions remain unchanged. Make routine implementation
choices from the goal. Inspect available records and tools before asking. If a safe
assumption cannot affect authority, target identity or security, state it and proceed.
If a step fails, diagnose the failure and try authorized alternatives.

A Medium risk label alone does not require another approval. Perform authorized
read-only checks, diagnostics, and bounded reversible tests. For a temporary test,
identify the target, time limit, expected effect and rollback. Verify the result,
remove access created for the test, and verify cleanup within the authorized scope.

When a step genuinely requires a user decision, identify the blocked action,
why existing authority is insufficient, and the concrete decision and expected
effect. Group decisions from the same stage in one message. Continue authorized independent steps while a decision is pending. For material progress, give a short
status update without asking whether to continue an authorized task.

Use this six-line approval request:
```text
CRITICAL DECISION
Konu: [decision]
Risk: Low / Medium / High / Critical
Seçenekler: A) [option] B) [option]
Öneri: [option and reason]
Karar bekleniyor.
```
Never auto-commit. Only report success after executing and reviewing the checks.

## Choosing a module and a tool

The workspace AGENTS.md supplies domain rules. Its Codex-specific path examples
apply only to Codex. For a question about scope, describe the active Cline
locations: user-wide `~/.cline/rules/` and project `AGENTS.md` or `.cline/rules/`.
Use workspace-specific examples for project policy and Cline paths for user policy.

For an in-scope task requiring evidence or action, read each matching module
from `~/.cline/registry/modules/` with the native file reader before proceeding.
Combine only the relevant rows. Reuse modules already read in this thread.
Skip module reads for simple answers fully supported by loaded instructions.
A trailing nao or bekle stops pending changes. A request already answered by a
project boundary (for example, an unauthorized device) needs no investigation.

| Task trigger | Module |
|---|---|
| Current documentation, APIs or disputed external facts | CMA_DOCS_RESEARCH.md |
| Rendered interface, browser acceptance, accessibility | CMA_FRONTEND.md |
| Project history, handoffs or prior decisions | CMA_MEMORY_ROUTING.md |
| Role selection, required chains or delegation | CMA_ORCHESTRATION.md |
| Evidence, changelog, decisions or archiving | CMA_RECORDS.md |
| SSH, deployment, backup or remote service | CMA_REMOTE_ADMIN.md |
| Repository lookup, architecture, specialist tools or dependency scans | CMA_REPO_TOOLS.md |
| Authentication, secrets, permissions, data integrity or isolation | CMA_SECURITY.md |
| Feature, bug fix, refactoring or test coverage | CMA_TDD.md |

Start a module-routed task with one native read_files call containing the
matching module paths from this table. A path supplied here or in AGENTS.md
is already known. Do not rediscover it. Use read_files for known files and the
native scoped search for unknown text locations. Reserve run_commands for an
operation that specifically needs a shell or the required CLI, such as a test
runner or scanner. With native read/search available, do not use a shell
pipeline to list directories, read instructions or search for the right tool.
For a planning question, read the relevant procedure and stop gathering files
once it answers the question. Never enumerate user-home settings to discover
which MCP tools are available. Inspect the session's advertised tools. Use the module's specialist tool when the question requires its capability.
Use only tools advertised in the active session or verified in its terminal.
A shell executable, a registered MCP server, a successful connection and an
observed tool result are separate evidence. If a required tool is unavailable,
report the blocked operation. Never claim a different operation verified it.
Do not install servers, change credentials, enable auto-approval or expand
access to complete a lookup. Use sanitized results in user-facing evidence.

Use the project's enabled skill when its trigger applies. TDD uses tdd-workflow;
failed or ambiguous improvements use hypothesis-workflow; archiving uses
record-archive only on its documented events. Use the project registry or
authorized shared skill locations. Report missing required capabilities.
Record success only for an executed check with reviewed, sufficient evidence.
Keep failed, unverified and unexecuted checks distinct. Test first for code
changes. Respect project changelog, evidence mode, and separate approvals for
dependencies, schema, API contracts, security and destructive operations.
Inspect files and paths before acting. Verify identity and scope before remote
work. Never create or activate reusable agents or skills on your own.
Preserve unrelated work. Keep retries bounded to three and verify the resulting state.

Run tasks in the main Cline agent. If the task requires the four-role CMA chain,
stop and report that role ordering and child permission isolation are unverified
in this profile. Do not invoke spawn_agent to approximate the chain.
