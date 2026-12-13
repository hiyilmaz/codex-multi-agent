# Cline in Zed with DeepSeek

Open a new Cline thread from Zed's ACP registry. Select the intended model in
the thread. Acceptance checks use Cline 3.0.76 and `deepseek/deepseek-v4-pro`.

## Install and scope

`bin/codex-project-init --variant cline /absolute/project/path` registers the
variant and uses the shared root AGENTS.md for workspace instructions.
Choose the scope of the CMA profile separately:

- Project: `bin/codex-user-install --variant cline --runtime-home /absolute/project/path/.cline`
- User: `bin/codex-user-install --variant cline` targets `~/.cline`.

Choose one scope for the same CMA rule. A new thread discovers the active
rule in `rules/cma-core.md`. In a shared AGENTS.md, paths under `~/.codex`
describe the Codex consumer; Cline has its own rules, settings and permissions.
The installer leaves model, provider, MCP and tool-approval settings to Cline.

The entry rule routes tasks to nine files under `registry/modules/`. Seven use
the common source. Memory and orchestration have Cline-specific instructions.
Cline can use its native file tools, terminal commands available to the agent,
and MCP tools advertised to that session. Project records supply history.
The four-role chain requires verified role ordering and child permission
isolation. Tasks that require that chain stop before delegation.

The installer supplies TDD, hypothesis, record archive (including its Python
helper) and orchestration gate skills. The installer reuses a shared definition under
`~/.agents/skills/` when its required files match the distributed version. A
different shared definition is preserved and reported before publication.

## Reinstall and verify

An identical reinstallation adds zero files. Different existing managed files
stop the installer during preflight. For an older profile, stage the new
version in a temporary runtime home, compare the files (the rule contains
rendered module paths), and preserve customized files. Apply reviewed
instruction changes only with approval, then rerun the installer. Keep backup
copies outside Cline's active rules and skills directories.

Use a fresh Cline thread for a behavioral check. Ask an ordinary question
whose answer is already in the project rules, then a separate question whose
answer exists only in a disposable file. Inspect actual tool requests,
permission outcomes and answers. In automated ACP checks use a local session
backend and a distinct hub port to prevent reuse of another profile. A missing
required connector, an unexecuted scan, or an unvisited UI must be reported
as such. A successful configuration check does not establish an external result.

[Zed Cline registry](https://zed.dev/acp/agent/cline) ·
[Cline configuration](https://github.com/cline/cline/blob/main/docs/getting-started/config.mdx)


## Public repository research

Use the CLI matching the Zed Cline agent to add the native public source.
`cline mcp add gitmcp https://gitmcp.io/docs --transport http --yes`
Start a fresh Cline thread. Use one registration if Zed already forwards it.
GitMCP is the only public upstream repository research provider in CMA. Report any missing evidence at the end of the turn.
