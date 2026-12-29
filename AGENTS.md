# KeyBrake agent entrypoint

KeyBrake is a local-first macOS menu-bar failsafe. Keep process control exact, keep recovery mouse-driven, and keep claims limited to verified operations.

Before changing recovery, process, network, helper, or privacy behavior, read:

- [`docs/KEYBRAKE_RECOVERY_CONTRACT.md`](docs/KEYBRAKE_RECOVERY_CONTRACT.md)
- [`docs/KEYBRAKE_CAPABILITY_MATRIX.md`](docs/KEYBRAKE_CAPABILITY_MATRIX.md)
- [`CONTRIBUTING.md`](CONTRIBUTING.md)

## Safety

- Do not edit TCC databases or restore TCC grants automatically.
- Do not run live network isolation, VPN disconnect, or sharing mutation through an active remote or primary development session. Use fixtures and [`docs/KEYBRAKE_SAFE_DEMO.md`](docs/KEYBRAKE_SAFE_DEMO.md) unless a staged Mac with a known recovery path is documented.
- Do not terminate processes by substring, run arbitrary shell commands, perform a global privacy reset, or target KeyBrake itself.
- Do not discard the user's uncommitted work. Do not force-push shared branches.
- Do not make the GitHub repository public. Do not merge pull request #1 unless the human maintainer explicitly asks.

## Proof

After `project.yml` changes, run `xcodegen generate`.

```bash
xcodegen generate
swift test --disable-sandbox --scratch-path /tmp/KeyBrakeSwiftPM
xcodebuild -project KeyBrake.xcodeproj -scheme KeyBrake -destination 'platform=macOS' test CODE_SIGNING_ALLOWED=NO
```

Do not claim Developer ID signing, notarization, privileged-helper approval, TCC execution, or live network isolation unless a corresponding receipt exists in [`docs/KEYBRAKE_VERIFICATION.md`](docs/KEYBRAKE_VERIFICATION.md).

Update the capability matrix when user-visible behavior changes. Commit coherent deliverables, push the active branch, and verify branch divergence; leave PR merge and GitHub visibility changes to the human maintainer.

## Last Rule — Shared Agent Dictionary (Dogfooding)

During this dogfooding phase, all agents must read and follow `/Users/michaeltran/AntiGravity/Agent-Manager/Agent-Dictionary-Standardized/README.md` and the canonical terms in `terms.json` in that directory. Use its labels and meanings consistently in instructions, plans, task records, handoffs and reports. When a term is missing, ambiguous or conflicts with current source, record the discrepancy and a sourced proposed definition for the dictionary's assigned writer; preserve the distinction between user approval, recipient acceptance, work progress, verification and delivery. Dictionary updates follow its schema and update procedure.

<!-- AGENT-CACHE-SEED:agent-cache-tether:ask-first:BEGIN -->
## Agent-Cache tether (ask before you discover)

- Ask the hub first: MCP `agent_cache_ask` with `repo_root` set to this repo and `question` set to "how do I ...". It returns the live symbols, lane protocols, linked skills, past PRs, banned patterns and checksum regions for the question.
- Before running a risky shell command, pass it as `command`. Matching banned patterns come back with the route to use instead.
- CLI fallback: `PYTHONPATH=<agent-cache>/src python3 -m agent_cache.packet_learning ask --repo . --question "<how do I ...>"`.
- This block and `.agent-cache-tether.json` are owned by the Agent-Cache seed `agent-cache-tether`. Change the seed, not this block. `tether heal` adopts local edits as a repo variant.
<!-- AGENT-CACHE-SEED:agent-cache-tether:ask-first:END -->

<!-- AGENT-CACHE-SEED:agent-work-rules:agent-work-rules:BEGIN -->
## Shared agent work rules (fleet seed `agent-work-rules`)

These rules apply in every repo. The full text and examples live in `~/.agents/agent-team-contract.md`; this block only routes to them.

- **Defense in depth; re-employ, never just remove.** Protect each behavior with more than one layer (guard or checksum, focused test, runtime check, fail-loud alert). A superseded or criticized mechanism that still works stays as a fallback, diagnostic, opt-in mode or lower layer. The simplest synchronous layer comes first, and a kept layer never delays it. Removal is the last resort: consumer trace, replacement owner, lossless migration, regression proof and the user's approval.
- **Additive evolution & before/after preservation (owner, 2026-12-29: "Build it. Document before and after behaviors. Make sure we do not lose features/funcitons/behaviors from old pipelines. Always add/scale/modular/improve.").** Before changing any pipeline or subsystem, inventory its existing public symbols, CLI flags, routes, and fallbacks (`$before-and-after`). Extend modularly through seams and adapters so old pipeline behaviors stay working; record concrete `Before:` and `After:` behavior lines in the commit message or receipt; never silently drop a public symbol, CLI flag, or behavior without an explicit replacement or owner approval (enforced by `scripts/guards/agentCacheGuard_additivePreservation_publicSymbolsCliFlags_astRatchet_guard_01.py`).
- **Solve blockers for the future.** Fix the cause at its owner so no later agent hits it again, with no per-case literals or repeated manual steps. Record the friction with its route the same turn.
- **No hardcoding.** Before writing a literal, check its owner, variability and comparator. UI sizes come from the owning container, measured at runtime. Thresholds come from their owner and fail loud when it is missing. Test expectations come from the same owner.
- **Fail loud.** Exit non-zero with one reason line. A fallback names itself `DEGRADED: <why>`. Never swallow an exception silently.
- **Looped work never stops at the end of a list.** Take the next triage item, in order:
  1. anything you broke, or a claim that turned out false;
  2. backlog and [Current PR + 1] items;
  3. fresh live audit findings;
  4. friction rows and reusable tools;
  5. sibling defects of the bug class just fixed.

  Ask the user only for design choices, reserved destructive steps or credentials.
- **Cut output waste.** Report results, not process. Filter tool output. Do not rerun checks on unchanged bytes.
- **Keep historical data.** Never delete old ledgers, receipts, memory stores or the unique commits on old branches. Back them up and index them instead.
<!-- AGENT-CACHE-SEED:agent-work-rules:agent-work-rules:END -->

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

- **Read the number before you decide (owner, 2026-12-23: "make sure you add metrics and stats so agents stop making stupid decisions").** Put the number in your report. No number: write `unmeasured`, never a guess.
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

<!-- AGENT-CACHE-SEED:fleetSeed_fleetOrder_hubOnlyMcp_enMasse_01:fleetOrder_seedOp_insert_01:BEGIN -->
## Fleet orders en masse + hub-only MCP (fleet seed `fleetSeed_fleetOrder_hubOnlyMcp_enMasse_01`, owner 2026-12-23)

Owner rule: give a fleet order once, to one lead agent, in plain words. The lead registers ONE fleet goal; every host lane implements it in its own worktree. One owner per fact — the change lives in exactly one place and every lane consumes it by sync, seed, or import; never thirty-seven variants.

- **Fan-out is mechanical:** lead registers one fleet goal via AgentTimer; live sessions on every harness pick it up through the hook; each lane implements, runs its cheap tests, and commits on its own branch; landings serialize through the tower queue. The owner never repeats the order per session.
- **Report numbers:** per lane — commit, tests, and process/load counts before and after. No number: write `unmeasured`, never a guess.
- **MCP is hub-only:** the shared hub (`127.0.0.1:2095`) owns exactly one backend per server type and multiplexes every session over HTTP. Never add a per-session stdio MCP server to any config (Claude, Codex, Gemini, Muse, or any harness); a new capability becomes a hub upstream or it does not get added.
- **Zero-use servers are deleted from configs** (transcript counts are the evidence). Exception: Bitwarden stays available through the hub so agents can log in (owner direction, 2026-12-23).
- **Cull protocol:** kill by exact PID only, parent and command re-verified inline immediately before the signal; TERM first, KILL only re-verified survivors; hub backends are untouchable; coordinate tree kills with peer sessions; recount and report after.
- Canonical owner: agent-cache `docs/governance/fleet_modules/fleet_seed_fleet_order_hub_only_mcp_01.md`; propagation: agent-cache `scripts/agentCacheSync_rustMoveover_pythonFallback_fleetSeed_propagate_01.py` (marker-bounded, idempotent). Change the seed there, not in repo copies.
<!-- AGENT-CACHE-SEED:fleetSeed_fleetOrder_hubOnlyMcp_enMasse_01:fleetOrder_seedOp_insert_01:END -->
