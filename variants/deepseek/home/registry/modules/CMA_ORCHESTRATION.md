# CMA orchestration in DeepSeek Harness

Use this module for delegation, role selection, and any project that requires
a review chain for the current task. Read the project declaration and apply
the orchestration-gate skill. For a simple single-agent task, stay in the main
session. A list of available roles grants no authority to start them.

The required sequence is planner -> tdd-guide -> code-reviewer -> security-reviewer.
The main agent implements after test guidance and before code review. Approval
of a plan does not establish tool support. This profile has no verified native
implementation of role ordering and child permission isolation. When the chain
is required, stop before implementation and report the missing capability.
Do not run spawn_agent, simulate roles in a single conversation, launch an
external CLI, or map the roles to Codex model aliases to fulfill the chain.
