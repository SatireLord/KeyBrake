#!/usr/bin/env python3
# AGENT-CACHE-SEED-FILE:repoGovernance_mathflashRigorRules_claudeLoadsAgents_buildOutputCommitRefuse_fleetSeed_01
"""Refuse commits that carry build output, editor junk, generated index dumps or oversize files.

Greppable:
  canonical: repoHygiene_stagedBuildOutput_oversizeFile_commitRefuse_guard_01
  aliases: repo hygiene guard; build artifact commit guard; junk file guard; size limit guard
  descriptors: pre-commit refusal of .build, .app, __pycache__, .DS_Store, xcuserdata, DerivedData,
               generated graph/index output and files over the size cap; sweep of already-tracked junk
  owner: agent-cache seeds/repoGovernance_mathflashRigorRules_claudeLoadsAgents_buildOutputCommitRefuse_fleetSeed_01 (edit there, then re-fire the seed; never edit a copy)
Keywords: build artifact committed, dumb files in repo, gitignore enforcement, oversize file, repo hygiene

usage:
  repoHygiene_..._guard_01.py staged          # pre-commit: check the staged files (exit 1 = refused)
  repoHygiene_..._guard_01.py tracked         # sweep: list junk already committed (exit 1 = found)
  repoHygiene_..._guard_01.py install-hook    # add this guard to the repo's active pre-commit hook

Per-repo settings live in `.repo-hygiene.json` (optional):
  {"max_file_bytes": 10000000, "allow_paths": ["Resources/Models/big.mlmodel"],
   "generated_patterns": ["docs/graphrag/", "hot-lookup-index.json"]}
A path in allow_paths passes every rule. A real exception needs the owner's words in the commit
(REPO_HYGIENE_OWNER_WORDS env var), which is printed, never silent.
"""
# 2026-12-01: written after build output was committed in GOLV (2,479 files) and MB4 (generated
# index files in 9ca0ccd3e, a 265 MB graph JSON rejected by GitHub). Owner: MathFlash rigor everywhere.
import json
import os
import re
import subprocess
import sys
from pathlib import Path

repoHygiene_junkPath_builtinPatterns_matchRegex_ruleTable_01 = [
    r"(^|/)\.build/", r"(^|/)DerivedData/", r"(^|/)[^/]+\.app/", r"(^|/)__pycache__/", r"\.pyc$",
    r"(^|/)\.DS_Store$", r"(^|/)xcuserdata/", r"(^|/)node_modules/", r"(^|/)\.codegraph/",
    r"\.xcresult/", r"(^|/)\.swiftpm/xcode/package\.xcworkspace/xcuserdata/",
]
repoHygiene_sizeCap_defaultMaxBytes_perFile_limit_01 = 10_000_000


def repoHygiene_gitCommand_stdoutText_run_capture_01(*gitArguments: str) -> str:
    repoHygiene_gitSubprocess_completedRun_exitAndOutput_handle_01 = subprocess.run(["git", *gitArguments], capture_output=True, text=True, check=False,
                                   cwd=Path(__file__).resolve().parent)  # 2026-12-01: the guard checks its own repo, never the shell folder
    if repoHygiene_gitSubprocess_completedRun_exitAndOutput_handle_01.returncode != 0:
        print(f"REPO HYGIENE FAIL: git {' '.join(gitArguments)}: {repoHygiene_gitSubprocess_completedRun_exitAndOutput_handle_01.stderr.strip()}", file=sys.stderr)
        raise SystemExit(2)
    return repoHygiene_gitSubprocess_completedRun_exitAndOutput_handle_01.stdout


def repoHygiene_repoSettings_fromJsonFile_load_config_01(repoHygiene_gitToplevel_repoRoot_folder_path_01: Path) -> dict:
    repoHygiene_settingsJson_repoRoot_filePath_location_01 = repoHygiene_gitToplevel_repoRoot_folder_path_01 / ".repo-hygiene.json"
    if not repoHygiene_settingsJson_repoRoot_filePath_location_01.exists():
        return {}
    try:
        return json.loads(repoHygiene_settingsJson_repoRoot_filePath_location_01.read_text())
    except ValueError as settingsDecodeError:
        print(f"REPO HYGIENE FAIL: .repo-hygiene.json is not valid JSON: {settingsDecodeError}", file=sys.stderr)
        raise SystemExit(2)


def repoHygiene_candidatePaths_junkOrOversize_findings_collect_01(repoHygiene_gitToplevel_repoRoot_folder_path_01: Path, repoHygiene_stagedOrTracked_candidate_repoRelative_paths_01: list[str]) -> list[str]:
    repoHygiene_repoSettings_decodedJson_ownerOverrides_config_01 = repoHygiene_repoSettings_fromJsonFile_load_config_01(repoHygiene_gitToplevel_repoRoot_folder_path_01)
    repoHygiene_ownerAllowed_exemptPaths_lookupSet_config_01 = set(repoHygiene_repoSettings_decodedJson_ownerOverrides_config_01.get("allow_paths", []))
    repoHygiene_perFile_sizeCap_maxBytes_resolved_limit_01 = int(repoHygiene_repoSettings_decodedJson_ownerOverrides_config_01.get("max_file_bytes", repoHygiene_sizeCap_defaultMaxBytes_perFile_limit_01))
    repoHygiene_junkPath_compiledRegex_matchers_rule_01 = [re.compile(repoHygiene_junkRegex_sourcePattern_ruleEntry_matchPattern_01) for repoHygiene_junkRegex_sourcePattern_ruleEntry_matchPattern_01 in repoHygiene_junkPath_builtinPatterns_matchRegex_ruleTable_01]
    repoHygiene_generatedOutput_pathFragments_repoConfig_rule_01 = [str(repoHygiene_generatedOutput_configFragment_ruleEntry_matchPattern_01) for repoHygiene_generatedOutput_configFragment_ruleEntry_matchPattern_01 in repoHygiene_repoSettings_decodedJson_ownerOverrides_config_01.get("generated_patterns", [])]
    repoHygiene_refusedPath_reasonLines_report_output_01 = []
    for repoHygiene_stagedOrTracked_candidate_repoPath_entry_01 in repoHygiene_stagedOrTracked_candidate_repoRelative_paths_01:
        if repoHygiene_stagedOrTracked_candidate_repoPath_entry_01 in repoHygiene_ownerAllowed_exemptPaths_lookupSet_config_01:
            continue
        if any(repoHygiene_junkRegex_sourcePattern_ruleEntry_matchPattern_01.search(repoHygiene_stagedOrTracked_candidate_repoPath_entry_01) for repoHygiene_junkRegex_sourcePattern_ruleEntry_matchPattern_01 in repoHygiene_junkPath_compiledRegex_matchers_rule_01):
            repoHygiene_refusedPath_reasonLines_report_output_01.append(f"build/editor output: {repoHygiene_stagedOrTracked_candidate_repoPath_entry_01}")
            continue
        if any(repoHygiene_generatedOutput_configFragment_ruleEntry_matchPattern_01 in repoHygiene_stagedOrTracked_candidate_repoPath_entry_01 for repoHygiene_generatedOutput_configFragment_ruleEntry_matchPattern_01 in repoHygiene_generatedOutput_pathFragments_repoConfig_rule_01):
            repoHygiene_refusedPath_reasonLines_report_output_01.append(f"generated output (regenerate it, do not commit it): {repoHygiene_stagedOrTracked_candidate_repoPath_entry_01}")
            continue
        repoHygiene_candidateFile_onDisk_sizeProbe_path_01 = repoHygiene_gitToplevel_repoRoot_folder_path_01 / repoHygiene_stagedOrTracked_candidate_repoPath_entry_01
        if repoHygiene_candidateFile_onDisk_sizeProbe_path_01.is_file() and repoHygiene_candidateFile_onDisk_sizeProbe_path_01.stat().st_size > repoHygiene_perFile_sizeCap_maxBytes_resolved_limit_01:
            repoHygiene_refusedPath_reasonLines_report_output_01.append(f"over {repoHygiene_perFile_sizeCap_maxBytes_resolved_limit_01} bytes ({repoHygiene_candidateFile_onDisk_sizeProbe_path_01.stat().st_size}): {repoHygiene_stagedOrTracked_candidate_repoPath_entry_01}")
    return repoHygiene_refusedPath_reasonLines_report_output_01


def repoHygiene_activePreCommit_guardLine_install_hook_01(repoHygiene_gitToplevel_repoRoot_folder_path_01: Path) -> int:
    repoHygiene_activeGitHooks_folder_resolved_path_01 = Path(repoHygiene_gitCommand_stdoutText_run_capture_01("rev-parse", "--git-path", "hooks").strip())
    if not repoHygiene_activeGitHooks_folder_resolved_path_01.is_absolute():
        repoHygiene_activeGitHooks_folder_resolved_path_01 = repoHygiene_gitToplevel_repoRoot_folder_path_01 / repoHygiene_activeGitHooks_folder_resolved_path_01
    repoHygiene_activePreCommit_hookScript_file_path_01 = repoHygiene_activeGitHooks_folder_resolved_path_01 / "pre-commit"
    repoHygiene_preCommit_guardCall_shellLine_install_01 = f'python3 "$(git rev-parse --show-toplevel)/scripts/guards/{Path(__file__).name}" staged || exit 1'
    repoHygiene_preCommit_priorHookScript_shellSource_contents_01 = repoHygiene_activePreCommit_hookScript_file_path_01.read_text() if repoHygiene_activePreCommit_hookScript_file_path_01.exists() else "#!/bin/sh\n"
    if repoHygiene_preCommit_guardCall_shellLine_install_01 in repoHygiene_preCommit_priorHookScript_shellSource_contents_01:
        print(f"repo hygiene: already in {repoHygiene_activePreCommit_hookScript_file_path_01}")
        return 0
    repoHygiene_activeGitHooks_folder_resolved_path_01.mkdir(parents=True, exist_ok=True)
    repoHygiene_activePreCommit_hookScript_file_path_01.write_text(repoHygiene_preCommit_priorHookScript_shellSource_contents_01.rstrip("\n") + "\n" + repoHygiene_preCommit_guardCall_shellLine_install_01 + "\n")
    repoHygiene_activePreCommit_hookScript_file_path_01.chmod(0o755)
    print(f"repo hygiene: added to {repoHygiene_activePreCommit_hookScript_file_path_01}")
    return 0


def repoHygiene_commandLine_modeDispatch_run_main_01(commandArguments: list[str]) -> int:
    repoHygiene_gitToplevel_repoRoot_folder_path_01 = Path(repoHygiene_gitCommand_stdoutText_run_capture_01("rev-parse", "--show-toplevel").strip())
    os.chdir(repoHygiene_gitToplevel_repoRoot_folder_path_01)
    repoHygiene_commandLine_requestedCheck_mode_name_01 = commandArguments[0] if commandArguments else ""
    if repoHygiene_commandLine_requestedCheck_mode_name_01 == "install-hook":
        return repoHygiene_activePreCommit_guardLine_install_hook_01(repoHygiene_gitToplevel_repoRoot_folder_path_01)
    if repoHygiene_commandLine_requestedCheck_mode_name_01 == "staged":
        repoHygiene_stagedOrTracked_candidate_repoRelative_paths_01 = repoHygiene_gitCommand_stdoutText_run_capture_01(
            "diff", "--cached", "--name-only", "--diff-filter=ACMR").splitlines()
    elif repoHygiene_commandLine_requestedCheck_mode_name_01 == "tracked":
        repoHygiene_stagedOrTracked_candidate_repoRelative_paths_01 = repoHygiene_gitCommand_stdoutText_run_capture_01("ls-files").splitlines()
    else:
        print(__doc__)
        return 2
    repoHygiene_refusedPath_reasonLines_report_output_01 = repoHygiene_candidatePaths_junkOrOversize_findings_collect_01(repoHygiene_gitToplevel_repoRoot_folder_path_01, repoHygiene_stagedOrTracked_candidate_repoRelative_paths_01)
    if not repoHygiene_refusedPath_reasonLines_report_output_01:
        if repoHygiene_commandLine_requestedCheck_mode_name_01 == "tracked":
            print("repo hygiene: no tracked junk")
        return 0
    repoHygiene_ownerOverride_typedWords_environmentVariable_reason_01 = os.environ.get("REPO_HYGIENE_OWNER_WORDS", "").strip()
    for repoHygiene_refusedPath_reasonLine_report_entry_01 in repoHygiene_refusedPath_reasonLines_report_output_01[:40]:
        print(f"  {repoHygiene_refusedPath_reasonLine_report_entry_01}", file=sys.stderr)
    if len(repoHygiene_refusedPath_reasonLines_report_output_01) > 40:
        print(f"  ... and {len(repoHygiene_refusedPath_reasonLines_report_output_01) - 40} more", file=sys.stderr)
    if repoHygiene_commandLine_requestedCheck_mode_name_01 == "staged" and repoHygiene_ownerOverride_typedWords_environmentVariable_reason_01:
        print(f"REPO HYGIENE OVERRIDE by owner words: {repoHygiene_ownerOverride_typedWords_environmentVariable_reason_01}", file=sys.stderr)
        return 0
    repoHygiene_reportHeadline_refusedOrFound_wording_word_01 = "refused" if repoHygiene_commandLine_requestedCheck_mode_name_01 == "staged" else "found"
    print(f"REPO HYGIENE {repoHygiene_reportHeadline_refusedOrFound_wording_word_01.upper()}: {len(repoHygiene_refusedPath_reasonLines_report_output_01)} file(s). Untrack with `git rm --cached <path>` and add the "
          f"pattern to .gitignore; a real large asset goes in .repo-hygiene.json allow_paths.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(repoHygiene_commandLine_modeDispatch_run_main_01(sys.argv[1:]))
