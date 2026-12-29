# LaTeX & Norwegian APA 7 Checklist

Technical verification checklist tailored to `v2027_master_core/` (`main.tex`, `packages.sty`, `biblatex` + `biber`).

## 1. Bibliography & APA 7 (Norwegian)
- [ ] Every `\parencite`, `\textcite`, and `\cite` key exists in `v2027_master_core/sources/references.bib` (verify via `python3 scripts/audit_core.py`).
- [ ] Correct APA 7 citation forms: `\parencite{...}` for parenthetical citations, `\textcite{...}` when author is part of the sentence, and page numbers (`\parencite[s.~XX]{...}`) for direct quotes.
- [ ] Author names parse cleanly in BibLaTeX (no stray parentheses like `Ma, Mark (Shuai)` that break rendering).
- [ ] Undated online sources render in Norwegian APA 7 (`u.å.`, not `nodate`).
- [ ] DOIs / URLs are accurate and formatted cleanly without broken line-wrap artifacts.
- [ ] BibTeX titles preserve proper capitalization for acronyms/proper nouns via braces (e.g., `{DNB}`, `{HR}`, `{RTO}`, `{S\&P 500}`).

## 2. LaTeX Structure & `packages.sty` Hygiene
- [ ] No duplicate package loads with conflicting options (watch `xcolor` in `packages.sty`).
- [ ] Case-exact file paths in `\input{...}`, `\import{...}`, and `\includegraphics{...}` (Overleaf runs Linux: `sections/` ≠ `Sections/`).
- [ ] All figures and tables have descriptive Norwegian captions, `\label{fig:...}` / `\label{tab:...}`, and are referenced in the text via `\autoref{...}`.
- [ ] Table captions placed **above** tables, figure captions **below** figures (APA 7 convention).
- [ ] Norwegian labels verified (`Figur`, `Tabell`, `Seksjon`, `Ligning`, `Kilde:`).
- [ ] Overleaf compiles with **0 errors** and no unresolved citations (`?`) or undefined references (`??`).
