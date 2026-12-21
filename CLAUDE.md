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
