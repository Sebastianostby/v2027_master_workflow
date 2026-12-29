# Decision Log

Record significant methodological, structural, scope, and workflow decisions here so both co-authors and future agent sessions know *what* was decided and *why*.

## Format

```markdown
### DEC-NNN — Short title
- **Date**: YYYY-MM-DD
- **Status**: Accepted | Proposed | Superseded
- **Context**: Why this decision was needed.
- **Decision**: What we chose.
- **Consequences**: Trade-offs, follow-ups, or constraints created.
```

---

### DEC-001 — Dual-repository architecture (personal workflow vs. shared Overleaf core)
- **Date**: 2026-12-29
- **Status**: Accepted
- **Context**: The thesis LaTeX source is synced via Overleaf's Git bridge (`v2027_master_core/`) and co-authored with Fredrik Strande Bruun, while Sebastian needs a personal space for agentic tooling, notes, outlines, checklists, and scripts without cluttering Overleaf.
- **Decision**: Keep `v2027_master_workflow` (GitHub) as Sebastian's exclusive outer workspace for tooling, planning, deep research notes, coding frameworks, reviews, and `.agents/` customizations, with `/v2027_master_core/` strictly gitignored in the outer repo and managed as the shared Overleaf Git repo.
- **Consequences**: Never run outer Git commits on `v2027_master_core/` files; always pull before editing `v2027_master_core/` (`git -C v2027_master_core pull --rebase`) since Fredrik may edit on Overleaf independently.

### DEC-002 — Primary empirical focus on DNB and Nordea with sector fallback
- **Date**: 2026-12-29 (from `prosjektskisse`)
- **Status**: Accepted
- **Context**: Both DNB (cut two fixed WFH days effective Oct 2026) and Nordea (announced review the next day) provide timely, high-profile Norwegian banking cases for studying RTO tightening.
- **Decision**: Target ~15 semi-structured interviews split across managers with personnel responsibility and employees in DNB and Nordea, supplemented by secondary media/public statements. If recruitment proves insufficient, expand to other Norwegian banking/finance firms with comparable WFH policy shifts.
- **Consequences**: Interview guides and anonymization rules must prevent indirect identification of specific teams/roles within DNB and Nordea; Sikt registration is mandatory prior to recruitment/collection.

### DEC-003 — Norwegian Bokmål with APA 7 via BibLaTeX/Biber
- **Date**: 2026-12-29 (from `v2027_master_core/packages.sty`)
- **Status**: Accepted
- **Context**: The thesis template (`main.tex`, `packages.sty`) is configured for NTNU Norwegian Bokmål (`babel[norwegian]`) and APA 7 (`biblatex`, `backend=biber`, `style=apa`, Norwegian strings).
- **Decision**: Write the thesis in academic Norwegian Bokmål (with English abstract as standard at NTNU) and manage all citations exclusively through `v2027_master_core/sources/references.bib`.
- **Consequences**: All BibTeX entries must be verified against source documents and follow Norwegian APA 7 rendering rules (e.g., `u.å.` for undated web sources, proper author formatting).

### DEC-004 — Overleaf-only LaTeX compilation
- **Date**: 2026-12-29
- **Status**: Accepted
- **Context**: Both co-authors compile in Overleaf, and no local TeX Live installation exists on this workstation.
- **Decision**: Compile the thesis exclusively through Overleaf rather than maintaining a local TeX toolchain.
- **Consequences**: Use `python3 scripts/audit_core.py` for pre-push static verification (includes, package clashes, BibTeX keys, citations) and verify clean PDF compilation directly in Overleaf after pushing.

### DEC-005 — Independent thesis status (no external commissioning company)
- **Date**: 2026-12-29 (from `masteravtale/Masteravtale_utkast.docx`)
- **Status**: Accepted
- **Context**: DNB and Nordea are the empirical case organizations, with internal contacts assisting with informant recruitment.
- **Decision**: Register the thesis (`BMLT5000`, supervised by Daniel Adrian Casoinic) as an independent NTNU thesis rather than writing on behalf of a company, while clarifying upfront whether either bank requires a confidentiality/student agreement before interviews.
- **Consequences**: Preserves full academic independence and public publication default unless a bank confidentiality agreement introduces restrictions (must be clarified before fieldwork).
