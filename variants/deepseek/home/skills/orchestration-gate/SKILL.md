---
name: orchestration-gate
description: Decide whether a DeepSeek Harness task can proceed in the main session or requires the project's CMA role chain.
---

Apply the workspace's orchestration mode and the current request. Simple
single-agent work can proceed within scope. An explicit request for delegation,
a required run-chain, or approved orchestration in ask-approval mode requires
the exact four-role CMA chain. Report the unsupported chain and stop before
delegating or implementing that work. Never substitute ordinary tool approval
for delegation approval or verified child permission isolation. If the scope
or approval is unclear, consult the installed CMA_ORCHESTRATION.md module.
