# Workflow Helper Scripts

Pure Python 3 (standard library only, zero external dependencies) scripts to inspect dual-repo health and audit `v2027_master_core/` **strictly read-only**.

## Available Scripts

### `repo_status.py`
Shows a unified dashboard of both repositories and verifies dual-repo + Sikt privacy boundaries.
```bash
python3 scripts/repo_status.py
```
- Confirms `/v2027_master_core/` is gitignored and untracked in the outer repository.
- Shows branch, ahead/behind status, dirty files, and recent commits for both outer (`v2027_master_workflow`) and inner (`v2027_master_core`, read-only).
- Warns if any untracked/staged file in the outer repo matches sensitive empirical patterns.

### `audit_core.py`
Performs a strictly read-only integrity audit of `v2027_master_core/`.
```bash
python3 scripts/audit_core.py
python3 scripts/audit_core.py --markdown   # Markdown output for review logs
```
Checks:
- LaTeX `\input` / `\import` / `\includegraphics` targets (case-sensitive, matching Overleaf's Linux filesystem).
- Duplicate `\usepackage` loads with conflicting options in `packages.sty` and English/Norwegian localization mismatches.
- `sources/references.bib` syntax hazards (e.g., parentheses in `author`, missing `year`/`date`) and cross-checks against `.tex` citations.
- Alignment between `sources/academic/*.pdf`, `sources/references.bib`, and `sources/litteraturmatrise.md` (missing PDFs, missing `.bib` entries, unverified `UTKAST` entries, stale `01_kilder/` paths).

## Design Rule

Scripts in this folder must **never** mutate files inside `v2027_master_core/` automatically. Any fixes to the thesis source must be reviewed and applied deliberately with Overleaf sync hygiene.
