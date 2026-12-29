---
name: overleaf-sync
description: >-
  Use this skill whenever the user asks to edit, commit, sync, pull, or push changes
  in the separate Overleaf repository (`v2027_master_core/`), or to check dual-repo sync status.
---

# Overleaf Sync Protocol (`v2027_master_core/`)

Safe workflow for synchronizing the co-authored Overleaf Git repository (`v2027_master_core/`, branch `main`) without polluting the outer repo or conflicting with co-author Fredrik Bruun's web edits.

## Prerequisites & Hard Rules
- Never run outer-repo `git add` / `git commit` on anything under `v2027_master_core/`.
- Always pass `-C v2027_master_core` (or `cd` inside a subshell) for core Git operations.
- Never `git push --force` to Overleaf.
- Do not modify `v2027_master_core/` unless the user has explicitly asked to edit the thesis repository.

## Steps

1. **Check dual-repo health first**:
   ```bash
   python3 scripts/repo_status.py
   ```
   Confirm `/v2027_master_core/` is gitignored and untracked in the outer repo.

2. **Pull latest Overleaf changes before editing**:
   ```bash
   git -C v2027_master_core status -sb
   GIT_TERMINAL_PROMPT=0 git -C v2027_master_core pull --rebase
   ```
   - Overleaf's HTTPS Git bridge requires an Overleaf Git token/password unless cached by a git credential helper. Using `GIT_TERMINAL_PROMPT=0` prevents non-interactive commands from hanging; if authentication fails, ask the user to run `git -C v2027_master_core pull --rebase` directly in their terminal before proceeding (or confirm their local `HEAD` is current).
   - If `v2027_master_core/` has uncommitted local edits, inspect them with `git -C v2027_master_core diff` before pulling.
   - If a rebase conflict occurs against an `Update on Overleaf.` commit, stop and resolve carefully with the user rather than discarding co-author edits.

3. **Apply requested edits inside `v2027_master_core/`**:
   - Use case-exact paths for `\input{}`, `\import{}`, and `\includegraphics{}` (Overleaf runs Linux).
   - Keep working scratch notes, review reports, and tooling out of `v2027_master_core/`.

4. **Run read-only audit & Sikt privacy check before committing**:
   ```bash
   python3 scripts/audit_core.py
   git -C v2027_master_core status -sb
   git -C v2027_master_core diff --stat
   ```
   Verify no new LaTeX/BibTeX issues were introduced and zero identifiable informant data is staged (see `reviews/checklists/sikt_anonymization.md`).

5. **Commit & push (only when user requests or approves)**:
   ```bash
   git -C v2027_master_core add <specific-files>
   git -C v2027_master_core commit -m "<concise message>"
   git -C v2027_master_core push origin main
   ```

6. **Post-push verification**:
   Remind the user to trigger/confirm a clean compile (0 errors, 0 unresolved citations) in Overleaf, since local TeX Live is not installed on this machine.
