---
name: thesis-review
description: >-
  Use this skill when the user asks to review, critique, proofread, fact-check, or audit
  a thesis chapter, section draft, bibliography, or LaTeX setup against NTNU MLT standards,
  APA 7 Norwegian formatting, academic prose quality, or Sikt anonymization rules.
---

# Thesis Review & QA Workflow

Systematic multi-lens review for thesis drafts and `v2027_master_core/` chapters. Keeps `v2027_master_core/` read-only unless the user explicitly asks to apply edits.

## Review Lenses

Load the relevant checklist(s) before reviewing:
- **Academic quality & red thread**: `reviews/checklists/chapter_review.md`
- **LaTeX & Norwegian APA 7**: `reviews/checklists/latex_and_apa7.md`
- **Privacy & anonymization**: `reviews/checklists/sikt_anonymization.md`

## Steps

1. **Run automated technical audit first**:
   ```bash
   python3 scripts/audit_core.py
   ```
   Include any relevant LaTeX, BibTeX, or missing-source findings in the review.

2. **Read target text alongside thesis context**:
   - Check alignment with FS1 (*underliggende drivere*), FS2 (*ledere vs. ansatte om fysisk tilstedeværelse*), and `planning/outline.md`.
   - Cross-check every citation key against `v2027_master_core/sources/references.bib` and verify whether cited sources have been human-checked (`research/notes/` vs. `UTKAST – ikke kontrollert` in `litteraturmatrise.md`).

3. **Evaluate systematically**:
   - **Red thread & structure**: Does every paragraph earn its place and advance the argument?
   - **Analytical balance**: Fair representation of both corporate/leader rationales and employee experiences; contextualization of international studies for Norwegian banking.
   - **Claim-source fidelity**: Flag unsupported assertions, over-generalizations, or secondary news treated as peer-reviewed evidence.
   - **Norwegian Bokmål style**: Consistent terminology (`DNB`, not `DnB`), crisp academic prose, zero AI boilerplate.
   - **Sikt/GDPR safety**: Flag any direct or indirect re-identification risks in empirical text or quotes.

4. **Write a dated review log (outer repo)**:
   Save findings to `reviews/logs/YYYY-MM-DD_<scope>.md`, grouped by severity (**Critical**, **Major**, **Minor/Polish**), with exact file/line references and concrete suggested fixes.

5. **Report clearly**:
   Summarize top priorities to the user and ask which fixes they want applied (and whether to edit `v2027_master_core/` via the `overleaf-sync` workflow).
