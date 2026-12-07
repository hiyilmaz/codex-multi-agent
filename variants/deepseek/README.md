# DeepSeek Harness

Install CMA with `bin/codex-user-install --variant deepseek` and initialize the workspace with `bin/codex-project-init --variant deepseek PROJECT`. An explicit `--runtime-home` takes precedence over `DSH_HOME`, then `~/.dsh`. Set the same home when launching Harness. Installation preserves custom files. On an exact match with a recognized older CMA policy, the installer keeps the former policy beside AGENTS.md and publishes the update atomically.

The standalone official runtime is `@deepseek-ai/dsh`. The tested package is `0.2.2-rc.5` under Node 24.15.0. Register the absolute executable path as a custom ACP agent in Zed with arguments `["--profile", "acp"]`. The global AGENTS.md and the workspace AGENTS.md apply together. Nine modules, four workflow skills and ten specialist-tool skills are installed under the runtime home. Project skill overrides can shadow global skills. Inspect the active catalog when validating a project.

CMA installs routing instructions. Provider authentication, server connections and tool permissions are managed by Harness. Verify ACP initialization, session creation and policy discovery independently of paid model prompts. The four-role chain requires verified ordered delegation and child permission isolation.

## Public repository research

The installed `registry/mcp/public-repo.cordis.yml` registers GitMCP over
Streamable HTTP. Pass it to `dsh --profile acp --patch PATH` for one
session or merge its entry into the Harness home patch.
GitMCP is the only public upstream repository research provider in CMA. Report any missing evidence at the end of the turn.
