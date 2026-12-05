# Cline in Zed with DeepSeek

Use the existing Cline ACP Registry entry in Zed. Open an agent thread, select
Cline and check the model picker. This profile was tested with Cline 3.0.76 and
the model selection `deepseek/deepseek-v4-pro`. Model and account choices belong
to Cline and the Zed session.

From the CMA repository run `bin/codex-user-install --variant cline` to add the
global CMA rule, its referenced modules and the TDD workflow. A shared
`~/.agents/skills/tdd-workflow/SKILL.md` takes precedence at install time.
Inspect the proposed files first in a separate directory using `--runtime-home /absolute/path`. All Cline
projects using the selected home can discover the rule. An existing different
managed file stops installation. Repeating an identical install preserves it.
User settings, credentials and MCP configuration belong to Cline.

Use `bin/codex-project-init --variant cline /absolute/project/path` for a CMA
project. The shared root AGENTS.md carries project-specific instructions.
Start a new Cline thread after installation. For automated checks with a
temporary profile, use a local session backend and a distinct hub port. A
shared background hub can retain the first profile across subsequent sessions. Check project and global rules
with distinct harmless instructions in a disposable workspace. Check edit
permissions by denying an edit, inspecting the file, then allowing it once.
Use single-agent tasks. The four-role chain is pending a native permission and
role-order acceptance test. No automatic tool approval is needed.

[Zed Cline registry](https://zed.dev/acp/agent/cline) ·
[Cline configuration](https://github.com/cline/cline/blob/main/docs/getting-started/config.mdx)
