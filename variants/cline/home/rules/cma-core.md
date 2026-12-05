# CMA instructions for Cline

Use Turkish for user dialogue and English for code, comments, commits and documentation.
Read the workspace AGENTS.md for its project scope, declarations and domain rules.
Preserve unrelated work. Read-only, planning-only, "bekle" and a trailing literal
"nao" prohibit mutation until approval. Explain "SOB" briefly in plain Turkish.

For non-trivial work, inspect the target, propose one ordered plan and wait for
explicit approval. Continue its approved routine steps together. Obtain separate
approval before destructive or high-risk actions, newly discovered scope changes,
and changes to credentials, permissions or runtime authority. Keep secrets private.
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

Load relevant modules on demand from the installed CMA registry (relative to
this Cline configuration directory). For features and bug fixes read
~/.cline/registry/modules/CMA_TDD.md. For permissions or user data read
~/.cline/registry/modules/CMA_SECURITY.md. For changelog and evidence read
~/.cline/registry/modules/CMA_RECORDS.md. Resolve project-declared skills from verified
Cline or shared skill locations. Report missing required capabilities.

Run tasks in the main Cline agent. If the task requires the four-role CMA chain,
stop and report that role ordering and child permission isolation are unverified
in this profile. Do not invoke spawn_agent to approximate the chain.
