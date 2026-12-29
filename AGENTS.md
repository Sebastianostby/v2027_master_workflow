# Project Context & Agent Instructions — Masteroppgave V2027

This file provides persistent context, dual-repository boundaries, Overleaf sync rules, and academic integrity constraints for all agent sessions in this workspace.

## 1. Thesis Overview

- **Institution / Program**: NTNU Handelshøyskolen (Fakultet for økonomi), Masteroppgave i Ledelse av teknologi (`ØAMLT`, emnekode `BMLT5000`)
- **Working Title**: *Når er fysisk tilstedeværelse på kontoret nødvendig? En kvalitativ studie av ledelse og samarbeid i gjennomdigitaliserte kunnskapsbedrifter*
- **Timeline**: Starting `11.01.2027`, submission target **Mai 2027** (exact Inspera date pending confirmation; project proposal written Høst 2026)
- **Authors**: Fredrik Strande Bruun & Sebastian Østby (shared thesis on Overleaf; this outer repo is **Sebastian's personal workflow workspace**)
- **Main Supervisor**: Daniel Adrian Casoinic (NTNU Handelshøyskolen; no co-supervisor). *Tip*: `v2027_master_core/example_submissions/no.ntnu_inspera_275256217_361568464.pdf` (Mai 2025, MLT) was supervised by Daniel and is a strong local benchmark for structure and expectations.
- **Background Courses (`Masteravtale_utkast.docx`)**: `TSOL425` (Teamledelse og teknologi), `BSOL4065` (Digital Transformation in Organizations), `BSOL4610` (Strategi og endring i teknologibedrifter), `MET410` (Kvalitativ metode for masteroppgave), `TMET410` (Forskningsmetoder)
- **Language & Style**: Academic Norwegian Bokmål (`babel[norwegian]`), APA 7 (`biblatex` + `biber`, Norwegian strings)
- **Topic (*Hjemmekontor-paradokset*)**: Independent qualitative study (not commissioned by an external company) of return-to-office (RTO) tightenings in highly digitalized Norwegian banking and finance organizations, centered on **DNB** (cut two fixed WFH days effective Oct 2026) and **Nordea** (announced policy review immediately after), recruiting via internal contacts (with fallback to other Norwegian banking/finance firms if needed).
- **Research Questions (from `v2027_master_core/prosjektskisse/masteroppgave-prosjektskisse.pdf` & `masteravtale/Masteravtale_utkast.docx`)**:
  1. **FS1**: *Hva er de underliggende driverne for å få de ansatte fysisk tilbake til kontoret?*
  2. **FS2**: *Hvordan vurderer ledere og ansatte hva som krever fysisk tilstedeværelse, når arbeidsoppgavene i stor grad kan utføres digitalt?*
- **Methodology**: Qualitative design combining ~15 semi-structured interviews (both managers with personnel responsibility and employees who can work remotely) as primary data with news articles/official statements as secondary context. Hybrid deductive + inductive thematic analysis comparing managers vs. employees and DNB vs. Nordea. Sikt registration required prior to data collection (confidentiality/student agreements with DNB/Nordea and privacy risk assessment to be clarified with supervisor).

---

## 2. Dual-Repository Architecture & Boundaries

This workspace intentionally contains **two completely separate Git repositories**:

| Repository | Path | Remote | Purpose |
| :--- | :--- | :--- | :--- |
| **Outer Workflow Repo** | `.` (`v2027_master_workflow`) | GitHub (`origin`, branch `main`) | **Sebastian's personal** agentic workflow setup, planning, outlines, deep reading notes, coding framework, review logs, prompts, helper scripts, `.agents/` skills |
| **Core Thesis Repo** | `v2027_master_core/` | Overleaf Git bridge (`origin`, branch `main`) | Shared thesis repository (Fredrik & Sebastian): LaTeX source, bibliography, source PDFs, figures, `masteravtale/`, `prosjektskisse/`, `example_submissions/` |

### Hard Boundary Rules
1. **`/v2027_master_core/` is gitignored in the outer repo.** Never force-add, stage, or commit any path inside `v2027_master_core/` from the outer repository.
2. **Treat `v2027_master_core/` as read-only by default** during planning, research, analysis, and review tasks. Only modify files inside `v2027_master_core/` when the user explicitly requests thesis/source edits.
3. **Never duplicate canonical thesis files** (`.tex`, `packages.sty`, `references.bib`) into the outer repo—avoid drift. Keep working notes, deep summaries, outlines, and review logs in the outer repo so Overleaf stays clean and fast.
4. **Never commit workflow tooling, scratch files, or raw notes into `v2027_master_core/`.**

---

## 3. Overleaf Sync Rules (Co-Authored Repository)

Because both co-authors (Fredrik & Sebastian) may edit in the Overleaf web UI (producing `Update on Overleaf.` commits on `main`):

1. **Always pull before editing `v2027_master_core/`**: Run `git -C v2027_master_core status -sb` and `git -C v2027_master_core pull --rebase` before making local edits inside the core repo.
2. **Keep core commits small, clean, and single-purpose** on `main` (Overleaf's Git bridge tracks a single linear branch). Never `git push --force` to Overleaf.
3. **Push promptly after verified edits**, and confirm with the user before pushing if the user has not explicitly asked to push.
4. **Overleaf platform constraints**:
   - Linux filesystem: paths in `\input{}`, `\import{}`, and `\includegraphics{}` are **case-sensitive** (`sections/` ≠ `Sections/`).
   - Empty directories are not synced over Git; keep a placeholder file if a folder must exist.
   - **Build environment (Overleaf-only)**: Compilation happens **exclusively on Overleaf** (no local TeX Live is installed or planned). Always run `python3 scripts/audit_core.py` before pushing LaTeX/BibTeX changes and verify compilation in Overleaf.
   - Avoid adding unnecessary large binaries into `v2027_master_core/` to respect Overleaf project size and compile limits.

---

## 4. Thesis Repository Layout (`v2027_master_core/`)

```text
v2027_master_core/
├── main.tex                       # Root LaTeX file (\documentclass[12pt]{article}, \input{./sections/tmp.tex})
├── packages.sty                   # NTNU IV-IMT template settings, BibLaTeX APA 7 (biber, Norwegian), fonts, TikZ
├── title.tex                      # Title page ("Masteroppgave V2027", Fredrik Bruun & Sebastian Østby)
├── images/                        # Figures and NTNU_logo.png
├── sections/                      # Modular chapter .tex files (currently placeholder tmp.tex)
├── sources/
│   ├── references.bib             # Canonical BibLaTeX database (APA 7, Norwegian)
│   ├── litteraturmatrise.md       # Shared concise matrix (6 codes: DRIVERE, EFFEKT, PERSPEKTIV, SPREDNING, METODE, ETIKK)
│   ├── academic/                  # Peer-reviewed / working paper PDFs named authorYYYY.pdf + LES_MEG.md
│   └── online/                    # Saved news/web PDFs (E24 DNB & Nordea articles) + index.md
├── interviews/                    # index.md (NO raw PII/audio/unredacted transcripts!)
├── masteravtale/                  # Draft NTNU thesis agreement (Masteravtale_utkast.docx)
├── prosjektskisse/                # Approved project proposal PDF (Høst 2026)
└── example_submissions/           # 4 reference NTNU theses (incl. 3 MLT 2025; 361568464 supervised by Daniel)
```

### Literature & Citation Conventions
- PDF naming standard in `sources/academic/`: `<firstauthorlastname><year>.pdf`, lowercase, no spaces/special characters (e.g., `bloom2024.pdf`), matching the citekey in `sources/references.bib`.
- Six thematic codes used across `litteraturmatrise.md`, `research/`, and `empirical/`: `DRIVERE`, `EFFEKT`, `PERSPEKTIV`, `SPREDNING`, `METODE`, `ETIKK`.
- Cite using BibLaTeX APA 7 commands: `\parencite{key}`, `\textcite{key}`, and `\parencite[s.~XX]{key}` for direct quotes.

---

## 5. Outer Workflow Layout (`v2027_master_workflow/`)

- `planning/` — `roadmap.md`, `outline.md`, `decisions.md`, `meetings/` (supervisor & co-author notes).
- `research/` — `search_log.md`, `notes/` (deep per-paper notes), `synthesis/thematic_map.md`.
- `empirical/` — Sikt checklist (`sikt_checklist.md`), `interview_guides/`, `coding/codebook.md` (anonymized only).
- `reviews/` — `checklists/` (`chapter_review.md`, `latex_and_apa7.md`, `sikt_anonymization.md`) and dated `logs/`.
- `prompts/` — Reusable prompt templates for deep reading, section briefs, and examiner (*sensor*) critiques.
- `scripts/` — Read-only Python 3 utilities:
  - `python3 scripts/repo_status.py` — Dual-repo Git & boundary status dashboard.
  - `python3 scripts/audit_core.py` — Read-only audit of `v2027_master_core/` (LaTeX includes, `packages.sty`, `references.bib`, PDFs, `litteraturmatrise.md`).
- `.agents/skills/` — On-demand project skills:
  - `overleaf-sync` — Safe Overleaf pull/edit/audit/push workflow.
  - `literature-intake` — Verified PDF reading, BibTeX/APA 7 checking, and thematic tagging.
  - `thesis-review` — Red-thread, academic Norwegian, APA 7/LaTeX, and Sikt review workflow.
  - `interview-prep-and-coding` — Semi-structured interview guide design and anonymized thematic coding.

---

## 6. Academic Integrity & Sikt / GDPR Privacy Rules

1. **Zero fabrication**: Never invent references, DOIs, statistics, quotes, or page numbers. Verify claims directly against the source PDF before citing in thesis text.
2. **Respect draft markers**: Entries tagged `UTKAST – ikke kontrollert` in `litteraturmatrise.md` or `research/notes/` must be verified against source PDFs before being relied upon in final prose.
3. **Strict Sikt / GDPR privacy**: **NEVER** store, stage, or commit raw audio/video recordings, un-anonymized interview transcripts, informant names/emails/phone numbers, linkage keys (*koblingsnøkkel*), signed consent forms, or indirectly identifying role/team details in **either** GitHub (`v2027_master_workflow`) or Overleaf (`v2027_master_core`).
4. **Neutral scholarly tone**: Write thesis content in concise, analytical academic Norwegian Bokmål, representing both management and employee perspectives fairly and explicitly contextualizing international literature for Norwegian banking/finance.
