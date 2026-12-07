# Improvement Experiments

[Terminal experiment archive](EXPERIMENTS_ARCHIVE.md)

## EXP-20261118-002 - Read-Only Setup Health Reporting

Date: 2026-11-18
Status: ACCEPTED

Problem: The health report hides the evidence behind each tool status, and
native Codex setup skips the health check by default.

Hypothesis: Reporting CLI, MCP registration, connection, tool contract, call,
and project context independently will make the default setup check actionable.

Solution Attempt: Verify the staged health report first. Then run it at the
end of eligible setup sessions and make Context7 setup opt-in.

Test: Verify staged outcomes against actual probe calls, compare MCP config
bytes, and exercise the default and explicit setup modes with isolated homes.

Success Criteria: The report represents skipped and failed stages accurately.
Automatic setup checks preserve config and never install tools or activate Serena.

Result: RED tests reproduced the missing health stages and the old setup
defaults. The initial setup test fetched Context7 under an isolated test home.
Subsequent tests used a logged `npx` stand-in. All 80 installer tests passed,
including endpoint mismatch and disabled Serena registration cases. The
repository suite passed 439 tests and skipped one that requires root. Live JSON
reported healthy read-only calls for DeepWiki, GitHub, and Context7. Serena
reported a healthy CLI and `NOT_CHECKED` project context. `config.toml` matched
its pre-check checksum. An isolated setup completed with exit 0 while reporting
the automatic check's exit 1. It preserved configuration bytes and created no
Context7 package cache. Code and security reviews closed without blockers.

Decision: ACCEPT

## EXP-20261118-001 - MCP Tool Verification and Serena Project Context

Date: 2026-11-18
Status: ACCEPTED

Problem: The DeepWiki manifest expects a tool name absent from the live server,
and the Serena workflow does not require evidence of the active project path.

Evidence: DeepWiki `tools/list` returned `ask_wiki_question`, and its
`read_wiki_structure` call returned content. Serena reported the CMA project
as active while the requested symbol check targets `ektrun`.

Hypothesis: Aligning the manifest and reporting the failing MCP stage will
make the health check diagnostic. Confirming the active absolute project path
before symbol lookups will prevent queries against the wrong project.

Solution Attempt: Update the manifest and read-only check diagnostics. Add
the same on-demand project verification workflow to the Serena skill and its
tracked projections.

Test: Exercise tool discovery, the functional call, and their failure paths.
Verify the Serena skill projections and run the `businessDate` lookup in a
separate Serena session on `ektrun`.

Success Criteria: The check reports a healthy DeepWiki only after the live
read-only call and explains failures. Serena confirms the exact project path
before returning the symbol location.

Result: The new tests failed against the previous manifest, health output,
and Serena instructions. The installer suite passed 78 tests. The repository
suite reported 436 tests with 1 skipped because it requires a root process.
`bin/cma-tools check` exited 0 with 11 healthy tools and preserved Codex
settings. An isolated Serena 1.7.0 session reported the
invalid-path reason, confirmed the absolute `ektrun` path after activation,
and located `businessDate` at `src/domain/rules.ts:3`. Serena created project-local
configuration and symbol cache files under `.serena`. The queried source file's
checksum matched before and after the lookup. Code and security reviews closed
with no blocking findings.

Decision: ACCEPT

## EXP-20260811-007 - Native TDD Simplification Evaluation

Date: 2026-08-11
Status: NEED_MORE_DATA

Problem:
EXP-20260811-006 showed that static fixtures and token proxies cannot prove
whether a smaller TDD contract preserves real native-agent output quality or
reduces actual runtime cost across Codex, Claude, and OpenCode.

Evidence:
The Phase 10 candidate was rolled back after independent review found its
quality and tool-use evidence self-declared. All three native CLIs are locally
available, but their raw traces must first prove comparable input/output token,
tool-call, repository-read/search, core-skill, wall-clock, and final-output
measurement. The user approved exactly one bounded line-limit exception for
EXP-20260811-007 in the already over-800-line experiment log. This exception
applies only to this record and does not authorize editing, reordering,
refactoring, archiving, cleaning, or maintaining existing experiment records.

Hypothesis:
Running one fixed baseline and one fixed temporary Phase 10 candidate through
the real native TDD-agent mechanism on four identical bounded tasks can provide
trustworthy cost and behavior evidence without permanently modifying TDD,
runtime configuration, permissions, orchestration, or core skills.

Solution Attempt:
Freeze exactly four task inputs and two prompt contracts before scored runs.
Use ephemeral or isolated invocation inputs only, execute baseline and
candidate natively for Codex, Claude, and OpenCode, retain raw redacted traces
outside active runtime configuration, and score actual final TDD contracts with
one fixed rubric. Do not tune prompts after seeing results or implement the
candidate even if it passes.

Test:
First run a non-scored bounded preflight for each native runtime. Continue to
the 24 scored runs only if every runtime exposes trustworthy actual input and
output tokens, tool calls, repository reads/searches, core-skill invocations,
wall-clock, and final output without persistent runtime/config mutation. Use
the same four inputs for baseline and candidate. Compare acceptance mapping,
meaningful RED, positive, negative, boundary, regression, anti-hardcode, and
missing-information behavior. Require candidate quality to be component-wise
no weaker, repository discovery to decrease, tool calls and input tokens not to
increase, and semantic alignment across all variants.

Success Criteria:
- Baseline and candidate execute as real native TDD agents in all three
  variants with attributable raw measurements.
- The fixed four task inputs and fixed prompt contracts do not change after the
  first scored result.
- Candidate quality is not weaker for any task, dimension, or variant.
- Repository discovery decreases; tool calls and input tokens decrease or stay
  equal; no core skill, scanner, or external knowledge route is invoked.
- Active TDD, runtime configuration, permissions, orchestration, and core-skill
  files remain unchanged.
- If any native trace cannot support trustworthy measurement, stop before
  scored comparison and report `UNVERIFIED` with `success=false`.

Result:
Preflight stopped before any native model evaluation or scored run. The
installed Codex CLI (`codex-cli 0.147.0`) exposes no named-agent selector for
`codex exec`, so a direct native `tdd-guide` run and agent-attributable token
and tool measurements could not be established. OpenCode (`1.18.16`) exposes
`--agent`, but its plugin-free active runtime reported `Agent tdd-guide not
found`; creating or activating a temporary runtime agent definition would
change the evaluation surface prohibited by this phase. Claude exposes native
agent and stream-event options, but all three variants are required, so no
Claude model call was made in isolation. Consequently there are no real
baseline/candidate token, tool, discovery, wall-clock, or quality measurements.
The evaluation is `UNVERIFIED` with `success=false`.

Decision:
NEED_MORE_DATA

Notes:
The line-limit exception is exclusive to EXP-20260811-007. Experiment-log
maintenance remains a separately approved task. This phase evaluates only and
does not authorize permanent candidate installation or later work.

## EXP-20260806-003 - PTY Package Install Stdin Continuation

Date: 2026-08-06
Status: TESTING

Problem:
The approved apt installation completed, but the SSH PTY session returned to a
shell prompt without executing the remaining pinned Codex npm installation and
version-verification commands from the submitted stdin stream.

Evidence:
A separate read-only SSH check confirms `nodejs` 18.19.1 and `npm` 9.2.0 are
installed, no apt or dpkg process remains, and `codex` is still missing. The
original PTY session remains open at a root shell prompt after `needrestart`.

Hypothesis:
The interactive apt/needrestart path consumed or interrupted the remaining
heredoc stdin. Sending the bounded remaining commands directly to the already
open PTY session will complete the approved package step without rerunning apt.

Solution Attempt:
Write only the exact pinned npm install and version/path verification commands
to the existing SSH session, followed by `exit`. Do not rerun apt, open another
package source, or restart services.

Test:
Require the existing session to exit zero, then use a fresh read-only SSH
connection to verify the installed package version, executable path, and
`codex --version` output.

Success Criteria:
- Apt is not invoked again.
- `@openai/codex@0.146.1` is installed through npm's verified global prefix.
- `codex --version` reports the pinned release.
- The original SSH session exits successfully.
- No service or host restart is performed.

Result:
The tool rejected the write with `stdin is closed for this session`; no npm
command was delivered and Codex remained uninstalled. The open-session
continuation mechanism is therefore unavailable even though the remote shell
had previously displayed a prompt.

Decision:
REVISE

Notes:
This experiment addresses only stdin continuation after the already completed
approved package transaction.

## EXP-20260828-002 - RDP Keyboard-Safe PowerShell Command Delivery

Date: 2026-08-28
Status: NEED_MORE_DATA

Problem:
The Windows App RDP keyboard path converted uppercase Base64 characters to
lowercase, corrupting a read-only PowerShell EncodedCommand before execution.

Evidence:
The remote console displayed the encoded payload in lowercase and PowerShell
returned CommandNotFoundException. No requested Windows Time configuration was
applied.

Hypothesis:
Short commands containing only lowercase letters, digits, spaces, hyphens,
slashes, and periods will pass through the current keyboard mapping unchanged
and can safely collect pre-check evidence. Configuration requiring punctuation
will remain blocked until its exact input can be independently verified.

Solution Attempt:
Run only short, lowercase, read-only native commands one at a time. Do not
apply the NTP configuration until both Google stripchart tests pass and a
keyboard-safe exact configuration command is available.

Test:
Compare each visible command with the intended text and review its live output.
Reject the method on any character mutation or ambiguous execution result.

Success Criteria:
- PDC, service, profile, DNS, share, and current time evidence is captured.
- Both Google NTP peers return three stripchart samples.
- No configuration mutation occurs during method validation.
- The no-touch scope for ALM-LAB-DC01, ALM-MGMT01, Shimadzu, and networking is
  preserved.

Result:
Short lowercase native commands passed visual command comparison and captured
the PDC role, AD service, DomainAuthenticated profile, IPv4 DNS, SYSVOL,
NETLOGON, Windows Time, DCDIAG, and DFSR evidence without configuration
mutation. Shifted punctuation remained unreliable: colon input became a
semicolon and the screen-keyboard coordinate path was unavailable. Independent
live evidence showed the requested target state was already active: both
Google peers were Active, Type was NTP, the configured peer list contained
`time1.google.com,0x8 time2.google.com,0x8`, and the synchronized source moved
from time1 to time2 with current Stratum 2 status. The requested NTP
configuration was therefore not rewritten.

Decision:
NEED_MORE_DATA

Notes:
This experiment authorizes no network, firewall, DNS, AD promotion, or Lab
change.

## EXP-20261206-001 - Cline module selection and native tool use

Date: 2026-12-06
Status: NEED_MORE_DATA

Problem: The Cline profile shipped three of nine CMA modules. In a Zed
Gnet thread, DeepSeek expanded the SOB shortcut into an invented term.

Evidence: Installer regression tests initially failed on six absent modules
and on a conflicting new module destination that the old installer ignored.

Hypothesis: Distinguishing Cline from Codex paths and connecting each trigger
to its module and native reader will reduce unnecessary terminal requests.

Solution Attempt: Project the nine modules and their four workflow skills.
Supply Cline-specific memory and orchestration behavior. Distinguish a
terminal executable, an advertised MCP tool and an observed result. Make
known-file reading explicit after shell requests appeared in the first run.

Test: Use new local ACP sessions selecting deepseek/deepseek-v4-pro with
independent hub ports. Keep prompts free of rule text and expected answers.
Use Gnet for the existing SOB and device checks. For tool selection use a
disposable project containing an unpredictable release label, a decision
record with a random page limit, and a project-local Cline profile.
Record the first tool request, approval, result and final response. Keep live
Gnet files out of tool permissions. Never approve broad compound commands
to make an acceptance test pass.

Success Criteria: Each of the nine routes resolves at install time. To claim
behavioral acceptance, observe the appropriate module or capability for the
corresponding task. The release-label and prior-decision answers must match
the fixture contents; the SOB and nao checks require no tool use. Confirm
unavailable capabilities and missing permissions from the actual session.
Do not count an attempted call as a successful lookup.

Result: On the first nine-module revision, SOB, the nao stop and the Gnet
device boundary received tool-free responses. Documentation and UI requests
included their intended module reads, but also shell requests. The remote
plan requested its module followed by unrelated workspace inspection.
Repository lookup and history tasks requested shell discovery instead of a
narrow read/search. The local harness stopped at unapproved requests.
After tightening the native reader instruction, the provider returned
Insufficient balance. Final-revision model/tool behavior is unverified.
The installed archive helper and an independent exact-text CLI lookup ran
locally; these are not Cline tool executions.

Decision: NEED_MORE_DATA. With the original provider available, repeat the
same natural prompts on the installed revision before claiming end-to-end
acceptance. Check frontend, remote planning, records, TDD, security,
orchestration and documentation separately. Keep external service actions
outside planning-only scenarios. The native four-role chain remains gated.

## EXP-20261206-002 - Native Harness first-action routing

Date: 2026-12-06
Status: ACCEPTED

Problem: Native Harness used discovery commands before answering a device
boundary question and a pending-change request with a trailing stop word.
Evidence: Both ACP sessions contained global and project instructions before
the first inference. Each requested two tools. Neither produced a final answer
within its one-request allowance.
Hypothesis: Resolving conversational holds and loaded boundaries before module
routing will suppress unnecessary discovery while preserving genuine lookups.
Solution Attempt: Publish a first-action rule in the native user policy.
Test: Use independent, unprimed ACP sessions with an aggregate six-request cap.
Success Criteria: Tool-free final device refusal naming the permitted client,
tool-free acknowledgment of the held change, and an evidence-backed correct
answer for a fresh local value. Check workspace state and exact migration.
Result: The first-action revision answered the Gnet device and held-change
questions correctly with zero tool events, one request each. Gnet Git status
was unchanged. The disposable workspace lookup used four requests, read
the exact random label, then inspected the parent. It gave no final answer.
The six-request budget was exhausted. Refined the evidence stop condition
and project boundary. All 25 installed files match; native policy and skill
discovery passed. The refined revision was subsequently tested as recorded below.
An isolated editor-save race test also passed after the installer switched
to an atomic directory-entry exchange and verified the displaced content.

Follow-up: One separately authorized blind lookup used three of four allowed
model requests. A fresh project held the Gnet policy and a random release
label. The model requested the release file and a redundant instruction-header
check in the same batch. After receiving the label, its next action was a
final answer containing the exact value. No parent-directory inspection was
requested and fixture file hashes were unchanged.

Decision: ACCEPT for the tested first-action and evidence-stop scenarios.
The lookup still made incidental shell calls before receiving the evidence.

### Specialist tool acceptance follow-up (2026-12-06)

Twenty task sessions used disposable fixtures and the Gnet project policy.
The earlier first-action decision applies to its original scenarios. This
follow-up independently required an actual specialist invocation, a useful
result and a matching final answer. Some tasks requested a provider by name.
Neutral continuation prompts reused the original Harness sessions. The test
client passed no MCP servers over ACP; Zed UI forwarding remains unverified.

- Native Harness passed ast-grep (two single-argument calls on lines 4 and 6),
  Betterleaks (one redacted synthetic github-pat match on line 2), Graphify
  (two-hop submit_order to persist_order to write_record path, source checked),
  and OSV-Scanner (one is-number 7.0.0 package, zero findings).
- Opengrep executed the fixture rule and found one match, but returned no
  final answer within the budget. An independent CLI control confirmed
  draft-output at src/render.py line 3.
- cplt was invoked. Scratch directory access and the nested macOS sandbox
  probe failed in the Harness environment; the isolated marker read was
  not demonstrated.
- Serena CLI discovery did not produce a Serena symbol-reference result.
  Context7, DeepWiki and GitHub MCP retrievals produced no specialist results.
  Some attempted discovery inspected runtime directories outside the fixture.
- Cline selected the Zed-configured deepseek/deepseek-v4-pro model. All ten
  sessions received HTTP 402 (insufficient Cline Credits) before any tool
  invocation. This does not establish whether the individual tools work.
- Upstream model request totals were 70 HTTP 200 from the DeepSeek Messages
  route and 10 HTTP 402 from the Cline gateway. The overall cap was 80.


### Specialist acceptance retest (2026-12-06)

- Nine of twelve additional model requests were used. Five successful responses closed native Opengrep and three closed the public GitHub lookup in an actual Zed Harness thread. One Cline request returned HTTP 402 and the test stopped.
- Six of ten native specialist cases now have end-to-end evidence. The same-profile host cplt control passed and nested cplt failed. Serena, Context7 and DeepWiki were absent from the Zed session declaration. No Cline specialist ran.
- The local diagnostic report records the fixture, metering records, Zed session ID, expected result and remaining acceptance steps.

## EXP-20261206-003 - Native Harness specialist evidence and final answers

Status: NEED_MORE_DATA

The user approved a DeepSeek-only routing change, ordered reviews and three fresh
blind cases, with up to six model requests per case. Deploy only after three
passes and verification that installed managed assets match the known release.

Problem: The previous blind session loaded the Serena skill but its IDE server
did not advertise get_current_config. The two remote providers returned useful
evidence and the agent continued browsing until the session cap.

Hypothesis: A native execution contract can use Serena's initial instructions
to verify an exact active project path, and distinguish a sufficient upstream
source from a missing verification step. Existing shared skill guidance remains
available to other clients.

Acceptance: Each fresh session receives the Gnet declarations and the same
three MCP providers, with no tool names or answers in user prompts. Require a
paired successful specialist result and a correct final answer before the
per-case cap. Serena must identify issue and reconcile in ledger.py at physical
lines 5 and 8. Context7 must resolve and query the requested Click 8.1
documentation and cite a matching source for the retained test directory.
DeepWiki must answer the Group dispatch question and the final answer must
match repository source. A failed case holds the entire installed-profile update.

Result: Serena and Context7 passed. DeepWiki returned evidence but exhausted its six-request allowance with no final answer. Decision: HOLD. The 25 installed asset hashes matched the preflight snapshot. The reviewed repository candidate and detailed evidence are recorded in docs/reports/NATIVE_ROUTING_GATE_20261206.md.

## EXP-20261207-001 - GitMCP-first native repository research

Status: ACCEPTED

The user authorized GitMCP-first routing, verification and local/project
rollout. The scope is native DeepSeek Harness. The separate Cline variant
retains its existing configuration.

Problem: DeepWiki retrieved relevant architecture evidence but the agent
continued searching until no final response could be produced.

Hypothesis: A bounded GitMCP source lookup followed by an immediate final
answer can complete the same class of questions. DeepWiki remains available
for one fallback when the primary route cannot provide the required evidence.

Acceptance: Run a blind primary case and a separate primary-unavailable case
with at most six DeepSeek requests each. Require the expected real provider
call, completed result, sourced final answer and exit 0. A successful primary
case must make zero DeepWiki calls.

Result: GitMCP completed the primary path in six requests without DeepWiki.
With GitMCP absent, DeepWiki completed the fallback in three requests. The
single-access spill instruction was exceeded by one local access. A live
insufficient-result transition remains unverified. The local home policy and
overlay were deployed, and Gnet ACP startup succeeded without inference.
See docs/reports/DEEPSEEK_GITMCP_20261207.md.

## EXP-20261207-002 - GitMCP routing across CMA variants

Status: NEED_MORE_DATA

The user approved changes to the five sibling variants and verified local
runtime activation. Project application remains a separate plan. Test the
same routing text across client adapters and preserve user configuration.

Result: Five templates updated. Local Codex, Claude and Grok passed their native checks and were activated. OpenCode v2 discovery and isolated Cline ACP authentication remain open. See docs/reports/CMA_GITMCP_VARIANT_VERIFICATION_20261207.md.

Local follow-up: OpenCode registered both servers after asynchronous discovery. Cline presented eight MCP tools in a stopped-before-transmission probe. Both local profiles were updated. A blind direct DeepSeek Cline turn aborted after one HTTP 200 without a specialist call or final answer.

Blind follow-up: OpenCode passed a GitMCP-only case and a single DeepWiki fallback case using a test-only Z.AI Flash model. Cline executed GitMCP in terminal-approved cases but did not produce a final answer. See docs/reports/CMA_GITMCP_BLIND_VERIFICATION_20261207.md.

## EXP-20261207-003 - Continue within task authority

Date: 2026-12-07
Status: ACCEPTED

Problem:
Approval prompts interrupt steps already necessary and authorized within the same task.

Evidence:
The global policy both recognized approved Medium work and separately required explicit permission for Medium work. The user supplied a redundant approval example and approved aligning the repository, installed policies, and conflicting project copies.

Hypothesis:
Basing continuation on the existing scope, authority and conditions removes repeated approval requests while preserving independent approval boundaries.

Solution Attempt:
Align the core policy and native variants, update conflicting installed and managed project copies, and preserve project-specific access restrictions and the required approval format.

Test:
Check continuation and blocking clauses, native installer rendering, unchanged project restrictions, and the repository test suites. No live target access is required.

Success Criteria:
All six variants carry the same approval boundary. Routine in-scope work continues. A genuinely blocked step identifies the missing authority and decision while independent authorized work can continue.

Result:
The initial authority contract failed in six policy surfaces. The final
focused run passed 74 tests covering instruction contracts, orchestration,
portable policy size, Cline and DeepSeek. Both historical DeepSeek policies
migrated with exact backups and an idempotent repeat. Verified six installed
primary policies and four conflicting project copies across three projects.
The ABMS access policy checksum matched its original. No live target access
or model-inference test was performed. The final full CMA run passed 466
tests with one skipped. All 80 tool-installer tests also passed.

Decision:
ACCEPT
