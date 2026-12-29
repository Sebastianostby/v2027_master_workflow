# V2027 Thesis Roadmap

**Project**: Masteroppgave i Ledelse av teknologi (`ØAMLT` / `BMLT5000`), NTNU Handelshøyskolen
**Working Title**: *Når er fysisk tilstedeværelse på kontoret nødvendig? En kvalitativ studie av ledelse og samarbeid i gjennomdigitaliserte kunnskapsbedrifter*
**Authors**: Fredrik Strande Bruun & Sebastian Østby
**Main Supervisor**: Daniel Adrian Casoinic (NTNU Handelshøyskolen; no co-supervisor)
**Timeline**: Start `11.01.2027` → Target submission **Mai 2027** (exact Inspera date pending confirmation)

> Fill in the exact May 2027 Inspera deadline, supervisor check-ins, and Sikt dates once confirmed.

## Phase 0 — Setup, Masteravtale & Core Hygiene
- [x] Establish dual-repo workflow (personal `v2027_master_workflow` + gitignored shared Overleaf `v2027_master_core`)
- [x] Confirm Overleaf-only LaTeX compilation (no local TeX Live)
- [x] Confirm main supervisor (Daniel Adrian Casoinic) and draft `masteravtale/Masteravtale_utkast.docx`
- [ ] Finalize & submit NTNU *Masteravtale* (confirm exact May 2027 deadline, clarify risk assessment with Daniel, check confidentiality agreement requirements with DNB/Nordea, and complete both students' submission details directly in the NTNU portal)
- [x] Resolve pre-existing LaTeX/bibliography issues in `v2027_master_core/` (cleaned `packages.sty`, `main.tex`, `references.bib`, `litteraturmatrise.md`; push to Overleaf and verify compile)

## Phase 1 — Ethics (Sikt) & Literature Foundation
- [ ] Hold kickoff alignment with Daniel Adrian Casoinic (scope, Masteravtale open points, Sikt risk assessment, chapter structure; benchmark against his supervised 2025 MLT thesis `no.ntnu_inspera_275256217_361568464.pdf`)
- [ ] Submit Sikt notification (*meldeskjema*) before any personal data collection (see [../empirical/sikt_checklist.md](../empirical/sikt_checklist.md))
- [ ] Check whether DNB and/or Nordea require any student/confidentiality agreement before interviewing
- [ ] Verify all 11 draft entries (`UTKAST – ikke kontrollert`) in `v2027_master_core/sources/litteraturmatrise.md` against source PDFs
- [ ] Replace `yang2022.pdf` erratum with full article (DOI `10.1038/s41562-021-01196-4`) and add `knowles2025` PDF/matrix entry
- [ ] Expand literature base (methodology texts from `MET410`/`TMET410` for qualitative/thematic analysis, institutional theory / isomorphism, Norwegian/Nordic workplace studies)

## Phase 2 — Fieldwork Preparation & Recruitment
- [ ] Draft and pilot semi-structured interview guides for (a) managers with personnel responsibility and (b) employees
- [ ] Finalize information letter and informed consent form (Sikt-compliant)
- [ ] Recruit target sample (~15 informants across managers & employees in DNB and Nordea; activate fallback to other Norwegian finance firms if needed)

## Phase 3 — Data Collection & Transcription
- [ ] Conduct ~15 semi-structured interviews using NTNU-approved recording/storage workflow
- [ ] Transcribe and strictly anonymize interviews (store raw audio/PII **outside** both Git repos)
- [ ] Collect supplementary secondary sources (official statements, media coverage, industry reports like Finans Norge / SSB)

## Phase 4 — Thematic Coding & Analysis
- [ ] Run hybrid deductive + inductive thematic coding using [../empirical/coding/codebook.md](../empirical/coding/codebook.md)
- [ ] Build cross-group comparison matrices (Managers vs. Employees; DNB vs. Nordea; Primary data vs. Official rationale)
- [ ] Validate key themes with supervisor and co-author

## Phase 5 — Drafting in Overleaf (`v2027_master_core/`)
- [ ] Replace `sections/tmp.tex` with modular chapter files under `v2027_master_core/sections/`
- [ ] Draft chapters iteratively: Metode → Teori → Empiri/Funn → Analyse og diskusjon → Introduksjon → Konklusjon → Sammendrag/Abstract & Forord
- [ ] Generate clean figures/tables (TikZ/PGFPlots or vector PDFs/high-res PNGs in `v2027_master_core/images/`)

## Phase 6 — Review, QA & Submission
- [ ] Full academic & red-thread review ([../reviews/checklists/chapter_review.md](../reviews/checklists/chapter_review.md))
- [ ] LaTeX & Norwegian APA 7 audit ([../reviews/checklists/latex_and_apa7.md](../reviews/checklists/latex_and_apa7.md))
- [ ] Final Sikt anonymization verification ([../reviews/checklists/sikt_anonymization.md](../reviews/checklists/sikt_anonymization.md))
- [ ] Final compile check on Overleaf and Inspera submission (Target: Mai 2027 — *confirm exact deadline*)
