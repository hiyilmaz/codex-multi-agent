# CMA Repository Tools Module

## Load When

Load for repository text or path search, architecture, structural AST patterns,
symbol references, dependency vulnerabilities, security scans, external
repository and documentation discovery, or risky command isolation.

## Do Not Load When

Do not load for simple answers or tasks that already have sufficient local
evidence. Do not load multiple discovery providers for the same question.

## Tool Selection

| Need | Tool |
|---|---|
| Exact text or path | `rg` |
| Architecture or cross-file dependency | Graphify |
| Structural AST pattern | `ast-grep` |
| Symbol references or refactor radius | Serena, explicit and lazy |
| SAST or source security analysis | Opengrep, conditional |
| Dependency CVE or package vulnerability | OSV-Scanner, conditional |
| Secret exposure | Betterleaks, conditional and redacted |
| Remote repository refs, releases, PRs, issues, or advisories | GitHub, lazy and read-only |
| Public upstream GitHub architecture or implementation | GitMCP, public repositories only |
| Version-specific library or framework documentation | Context7, required and lazy |
| Risky or untrusted command requiring stronger isolation | cplt, only when approved and ordinary sandbox is insufficient |

## Rules
- Use local repository evidence first and stop when it is sufficient.
- Use only one external provider for one evidence need by default.

- For public upstream GitHub architecture or implementation, use GitMCP.
  Search narrowly and cite the commit-pinned upstream code or documentation.
  Read only the evidence needed to answer. When GitMCP is unavailable or
  insufficient, give the supported answer and state the evidence gap.
  Do not call DeepWiki, including as a fallback. Send only public repository
  identifiers and scoped public queries to GitMCP.
- Use the narrowest sufficient tool.
- Do not query multiple discovery tools for the same question.
- Apply only the discovery steps needed to answer the question.
- Stop discovery when sufficient evidence exists.
- Keep MCP providers and scanners outside the default task path.
- Report unavailable tools; never silently widen the route.
- Source-check Graphify output before treating it as evidence.
- Load `CMA_SECURITY.md` in addition to this module for security scans.
- Load `CMA_DOCS_RESEARCH.md` in addition to this module for current or
  version-specific external claims.
- cplt is an orthogonal execution gate, not a discovery or scanner route; load
  `CMA_SECURITY.md` and preserve every independent execution approval.

## Graphify index lifecycle

- Use Graphify on demand for architecture and cross-file impact. Skip graph work at session start and for exact text, path or symbol lookups.
- Inspect index metadata before querying. Compare the indexed path set and recorded content fingerprints with the scoped working tree, including uncommitted edits, additions, renames and deletions. A clean Git status or the presence of a graph alone cannot establish freshness.
- Reuse a current index. When local index writes are authorized, run `graphify update .` once from the scoped project root before the next relevant query if the code index is missing or stale. Recheck freshness after the update. Preserve curated graph data and respect rebuild safeguards.
- If a current index cannot be established or safely built, report the limitation and verify the answer from scoped source. For read-only tasks with a missing or stale index, go directly to source without attempting a write. For a current index in a read-only task, use source directly if the installed query writes cache metadata.
- Query a current index with `graphify query "<question>" --budget 500`. Narrow a truncated query before increasing the budget. This budget applies to graph output only. Verify critical callers and tests in source.
- Reconsider CodeGraph if a verified critical caller is missed on a large project or measured index maintenance materially slows the work.

Routing only selects a candidate tool. It grants no authority to execute, install, configure, connect, scan, build a graph, access the network, handle credentials, mutate state, or synchronize active `${CLAUDE_CONFIG_DIR}`.
