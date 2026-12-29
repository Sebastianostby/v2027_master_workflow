#!/usr/bin/env python3
"""Dual-repository status dashboard for v2027_master_workflow and v2027_master_core.

Strictly read-only: inspects git state and boundary guards without modifying either repo.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORE = ROOT / "v2027_master_core"

SENSITIVE_PATTERNS = (
    re.compile(r"\.(m4a|mp3|wav|ogg|flac|mp4|mov)$", re.IGNORECASE),
    re.compile(r"(koblingsn[oø]kkel|unredacted|signert|signed|pii)", re.IGNORECASE),
    re.compile(r"(^|/)raw/", re.IGNORECASE),
    re.compile(r"^private/", re.IGNORECASE),
)


def run_git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def summarize_repo(label: str, repo: Path, log_count: int = 3) -> None:
    print(f"=== {label} ({repo.name}) ===")
    if not (repo / ".git").exists():
        print("  [ERROR] Not a git repository!")
        return

    status = run_git(repo, "status", "-sb")
    lines = [line for line in status.stdout.splitlines() if line.strip()]
    header = lines[0] if lines else "(unknown branch)"
    dirty = lines[1:]
    print(f"  Branch : {header}")
    print(f"  Dirty  : {len(dirty)} file(s)")
    for line in dirty[:10]:
        print(f"    {line}")
    if len(dirty) > 10:
        print(f"    ... and {len(dirty) - 10} more")

    remotes = run_git(repo, "remote", "-v").stdout.splitlines()
    fetch_remote = next((r for r in remotes if "(fetch)" in r), None)
    if fetch_remote:
        print(f"  Remote : {fetch_remote}")

    log = run_git(repo, "log", f"-n{log_count}", "--oneline").stdout.splitlines()
    if log:
        print("  Recent commits:")
        for entry in log:
            print(f"    {entry}")
    print()


def check_boundaries() -> list[str]:
    issues: list[str] = []
    print("=== Boundary & Privacy Guards ===")

    # 1. Confirm v2027_master_core is ignored in outer repo
    ign = run_git(ROOT, "check-ignore", "-v", "v2027_master_core")
    if ign.returncode == 0:
        print(f"  [OK]   v2027_master_core ignored ({ign.stdout.strip()})")
    else:
        msg = "v2027_master_core is NOT ignored by outer .gitignore!"
        print(f"  [FAIL] {msg}")
        issues.append(msg)

    # 2. Confirm nothing under v2027_master_core is tracked in outer git index
    tracked = run_git(ROOT, "ls-files", "v2027_master_core").stdout.strip()
    if not tracked:
        print("  [OK]   0 files under v2027_master_core tracked in outer git index")
    else:
        msg = "Files under v2027_master_core are tracked in the outer git index!"
        print(f"  [FAIL] {msg}")
        issues.append(msg)

    # 3. Scan outer git status (tracked/staged/untracked) for sensitive empirical patterns
    porcelain = run_git(ROOT, "status", "--porcelain").stdout.splitlines()
    flagged: list[str] = []
    for line in porcelain:
        path = line[3:].strip()
        if any(pat.search(path) for pat in SENSITIVE_PATTERNS):
            flagged.append(path)
    if not flagged:
        print("  [OK]   No sensitive empirical/PII filenames detected in outer status")
    else:
        for path in flagged:
            msg = f"Potential sensitive/PII file visible in outer git status: {path}"
            print(f"  [WARN] {msg}")
            issues.append(msg)

    print()
    return issues


def main() -> int:
    summarize_repo("Outer Workflow Repo", ROOT, log_count=3)
    summarize_repo("Overleaf Core Repo (read-only)", CORE, log_count=5)
    issues = check_boundaries()
    if issues:
        print(f"Result: {len(issues)} boundary warning(s)/error(s) found.")
        return 1
    print("Result: Dual-repo boundaries verified cleanly.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
