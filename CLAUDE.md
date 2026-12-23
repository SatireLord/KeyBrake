<!-- AGENT-CACHE-SEED:repoGovernance_mathflashRigorRules_claudeLoadsAgents_buildOutputCommitRefuse_fleetSeed_01:claudeMd_agentsImport_rulesLoad_seedOp_insert_01:BEGIN -->
Claude Code does not load `AGENTS.md` by itself; this import makes every Claude session here load the repo rules, including the Rust-moveover seed below.

@AGENTS.md
<!-- AGENT-CACHE-SEED:repoGovernance_mathflashRigorRules_claudeLoadsAgents_buildOutputCommitRefuse_fleetSeed_01:claudeMd_agentsImport_rulesLoad_seedOp_insert_01:END -->

<!-- AGENT-CACHE-SEED:fleetSeed_rustMoveover_pythonFallback_wiredIn_01:rustMoveover_pythonFallback_seedOp_insert_01:BEGIN -->
## Rust moveover, Python stays wired in (fleet seed `fleetSeed_rustMoveover_pythonFallback_wiredIn_01`, owner 2026-12-16)

Owner rule: convert all Python scripts and tools into Rust, keep Python as the wired fallback, and make sure there is no feature loss. Everything must remain wired in.

- **Rust is the primary path for every converted tool; the exact Python original stays wired behind the same entry point as the fallback.** Nothing is deleted, unwired, or shadowed during the transition. New tools are written in Rust first, with a Python fallback twin only where a Python original already exists or the owner asks for one.
- **Fallback trigger:** the entry point runs Rust first; it falls back to the Python original only when the Rust binary is missing/not executable or exits with a crash (signal death, or a code the tool does not use as a contract result). On fallback it prints `DEGRADED: rust path unavailable (<why>); python fallback engaged` to stderr and propagates the Python stdout/stderr/exit contract unchanged.
- **Contract exit codes are never fallback triggers** (for example exit 1 meaning "findings found"): the router propagates documented contract codes from Rust.
- **No feature loss gate:** a conversion is done only when a parity check over the tool's documented modes — normal, boundary/invalid input, `--help`/usage errors, `--json` shapes, and exit codes — shows identical stdout and exit code between the Rust and Python paths. Until parity passes, Python stays primary for that tool and the Rust twin is additive only.
- **Removing a Python fallback needs the owner's explicit approval** after parity plus a soak period (defense in depth: re-employ, never just remove).
- Canonical owner: agent-cache `docs/governance/fleet_modules/fleet_seed_rust_moveover_python_fallback_01.md`; propagation: agent-cache `scripts/agentCacheSync_rustMoveover_pythonFallback_fleetSeed_propagate_01.py` (idempotent, marker-bounded; re-running it heals every AGENTS.md/CLAUDE.md). Change the seed there, not in repo copies.
<!-- AGENT-CACHE-SEED:fleetSeed_rustMoveover_pythonFallback_wiredIn_01:rustMoveover_pythonFallback_seedOp_insert_01:END -->

<!-- AGENT-CACHE-SEED:fleetSeed_commitHookParallelJobs_cheapChecksFirst_shipOrder_01:commitHookParallelJobs_seedOp_insert_01:BEGIN -->
## Commit hooks: parallel guard jobs, cheap checks first (fleet seed `fleetSeed_commitHookParallelJobs_cheapChecksFirst_shipOrder_01`, owner 2026-12-20)

Owner direction: measure the slowest ship steps and take them on without breaking the queue; the MathFlash pattern below is seeded fleet-wide.

- **Independent read-only guards run in parallel with a fail-fast collector:** per-job logs, first failure's reason shown, any failure refuses. Mutating or order-dependent steps stay sequential.
- **Cheap changed-file guards before expensive warm-ups:** naming/header/SOP changed-path checks run before any typecheck warm-up (registry invocations verbatim), so a cheap refusal costs seconds, not a full warm-up.
- **Slow whole-repo Python guards become Rust cashier twins** behind the same entry point, exact Python as wired fallback (exit 0/1/2 contract; `DEGRADED:` line + fallback only on missing/stale/crash; parity proven before Rust goes primary). Never weaken a guard to speed it up.
- **Whole-repo ratchets memoize per file** in the shared action cache (closure-keyed); warm totals must equal cold totals exactly.
- Guard verdicts identical before/after (known-good passes, known-bad refused, same lines) with before/after seconds recorded. No GitHub Actions minutes; hostless/typecheck queue discipline unchanged.
- Canonical owner: agent-cache `docs/agents/guides/fleetCommitHook_parallelGuardJobs_cheapChecksFirst_shipOrder_guide_01.md` (seed owner `docs/governance/fleet_modules/fleet_seed_commit_hook_parallel_guard_jobs_cheap_checks_first_01.md`); propagation: agent-cache `scripts/agentCacheSync_rustMoveover_pythonFallback_fleetSeed_propagate_01.py` (marker-bounded, idempotent). Change the seed there, not in repo copies.
<!-- AGENT-CACHE-SEED:fleetSeed_commitHookParallelJobs_cheapChecksFirst_shipOrder_01:commitHookParallelJobs_seedOp_insert_01:END -->

<!-- AGENT-CACHE-SEED:fleetSeed_structuralCodeIntel_cursorSafeAutomation_measureFirst_01:structuralCodeIntel_seedOp_insert_01:BEGIN -->
## Structural code tools, cursor-safe Mac automation, numbers before decisions (fleet seed `fleetSeed_structuralCodeIntel_cursorSafeAutomation_measureFirst_01`, owner 2026-10-29 and 2026-12-23)

The owner's tool list, pasted many times since 2026-10-28: "CLI-integration, SwiftSyntax, AST, CST, joins, Tree-Sitter, Indexing, CodeGraph, look beyond superficial level—also use FCG, Stack Graph, MDG, HCT, Tuist, Tree-Sitter, Swiftc, Repograph, BetterTouchTool, Hammerspoon, Karabiner-Elements, SwiftBar, yabai, skhd-compatible skhd-zig". The tools are on this Mac, except an outside Stack Graph provider (see below). Use them in this repo. Do not make the owner paste the list again.

- **Read the number before you decide (owner, 2026-12-23: "add metrics and stats so agents stop making stupid decisions").** Put the number in your report. No number: write `unmeasured`, never a guess.
  - Machine load, before any build, index or big search: `~/.agent-cache/bin/agent-cache-machine-route status`. Overloaded: do work that needs no build.
  - Index health, before trusting a lookup: `env PYTHONPATH=/Users/michaeltran/AntiGravity/agent-cache/src /opt/homebrew/bin/python3 -m agent_cache.codegraph_health --all` (`ok` or `FAIL` with the reason). `--all` lists only checkouts that have a `.codegraph/`; `--repo <checkout>` answers for one and says `no_index`. File, node and edge counts: `codegraph status <repo>`.
  - Blast radius, before an edit: `codegraph explore -p <repo> "<symbol>"` (MCP `codegraph_explore`) lists the callers of each symbol and whether a test covers it.
  - Tools present: MCP `mcp__agent-cache-kernel__inspect_integrations` with `repo_path`. Its `summary` counts available, unavailable and internal layers and names the missing ones.
- **Structure first, grep last.** Find the owner, the callers and the module before you edit.
  - CodeGraph (symbols, callers, call paths): `codegraph query -p <repo> "<name>"`. No `.codegraph/` here: say so, then use the layers below.
  - AST, CST, FCG (call graph), MDG (module dependency), HCT (containment), Repograph, indexing, for any repo: MCP `mcp__agent-cache-kernel__build_structural_graphs` with `repo_path`. It can time out while the Mac is overloaded; check load first.
  - Swift compiler facts without a build: `xcrun swiftc -parse <file>`. Concrete syntax and byte ranges: `tree-sitter parse <file>`. Target membership: the Tuist manifests (`Project.swift`, `Tuist/`).
  - Stack Graph (name resolution): no outside provider is installed. Use CodeGraph, and in MB4 `MB4Notes-Swift/docs/graphrag/stack-graph-resolution-index.json`.
  - MB4 deep joins: `python3 MB4Notes-Swift/script/code_intel_sme.py look --symbol <ExactSymbol> --deep --json`.
- **Drive Mac apps by command, never the pointer.** macOS XCUITest, CUA clicks and synthetic mouse events take the owner's cursor.
  - Hammerspoon `hs -c '<lua>'` (accessibility actions), yabai `yabai -m query --windows` (windows), skhd (hotkeys; the skhd.zig build takes the same commands), Karabiner-Elements `karabiner_cli` (key profiles), BetterTouchTool (named triggers), SwiftBar (menu-bar scripts).
  - Before calling an interaction impossible, look for a registered command, an accessibility identifier or an existing Hammerspoon or BetterTouchTool script. Extend that owner.
- **Graph output is a lead, not proof.** Confirm the declaration and call site in source, then run the focused check.
- Canonical owner: agent-cache `docs/governance/fleet_modules/fleet_seed_structural_code_intel_cursor_safe_automation_measure_first_01.md`; propagation: agent-cache `scripts/agentCacheSync_rustMoveover_pythonFallback_fleetSeed_propagate_01.py` (marker-bounded, idempotent). Change the seed there, not in repo copies.
<!-- AGENT-CACHE-SEED:fleetSeed_structuralCodeIntel_cursorSafeAutomation_measureFirst_01:structuralCodeIntel_seedOp_insert_01:END -->
