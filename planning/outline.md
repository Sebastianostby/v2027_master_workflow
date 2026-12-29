# Working Thesis Outline

This working blueprint maps the thesis narrative, research questions, literature codes, and planned LaTeX files in `v2027_master_core/sections/`. Update this file before restructuring `main.tex`.

## Core Problem & Research Questions (from `prosjektskisse`)

- **Core phenomenon**: *Hjemmekontor-paradokset* — why highly digitalized Norwegian banking and finance organizations (DNB, Nordea) tighten flexible remote-work arrangements despite technological independence and mixed/negative evidence on productivity/satisfaction.
- **FS1 (RQ1)**: *Hva er de underliggende driverne for å få de ansatte fysisk tilbake til kontoret?*
- **FS2 (RQ2)**: *Hvordan vurderer ledere og ansatte hva som krever fysisk tilstedeværelse, når arbeidsoppgavene i stor grad kan utføres digitalt?*

## Proposed Chapter Architecture (NTNU MLT Standard)

> Confirm exact chapter naming/order and whether to switch `\documentclass` from `article` to `report`/`book` (or keep `article` with `\section` as chapters) with your supervisor.

| Planned File (`v2027_master_core/sections/`) | Working Title | Primary Focus | RQs | Literature Codes | Status |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `00_forord.tex` | Forord | Acknowledgments (informants, supervisor, contacts) | — | — | Not started |
| `00_sammendrag.tex` | Sammendrag & Abstract | Concise Norwegian + English summary (purpose, method, findings, implications) | FS1, FS2 | All | Not started |
| `01_introduksjon.tex` | 1. Introduksjon | Background (post-COVID hybrid norm, DNB/Nordea Oct 2026 shift), *hjemmekontor-paradokset*, problem statement, FS1 & FS2, scope & structure | FS1, FS2 | `DRIVERE`, `SPREDNING` | Not started |
| `02_teori.tex` | 2. Teoretisk rammeverk | Hybrid/remote work & RTO drivers; productivity, collaboration & culture; psychological contract, autonomy, control & proximity bias; industry spread / tipping points | FS1, FS2 | `DRIVERE`, `EFFEKT`, `PERSPEKTIV`, `SPREDNING` | Not started |
| `03_metode.tex` | 3. Metode | Research design (qualitative multi-case / comparative focus on DNB & Nordea), sampling (~15 managers & employees + fallback), semi-structured interviews & secondary docs, thematic analysis (deductive + inductive), quality criteria (troverdighet/overførbarhet), Sikt & ethics | FS1, FS2 | `METODE`, `ETIKK` | Not started |
| `04_empiri.tex` | 4. Empiri / Funn | Structured presentation of anonymized interview findings + secondary official rationale, contrasting managers vs. employees and DNB vs. Nordea | FS1, FS2 | `DRIVERE`, `PERSPEKTIV`, `EFFEKT` | Not started |
| `05_diskusjon.tex` | 5. Analyse og diskusjon | Synthesizing empirical findings with theory: (a) official vs. underlying RTO drivers (FS1), (b) divergent leader/employee assessments of physical presence (FS2), (c) tension between stated rationale and lived experience | FS1, FS2 | `DRIVERE`, `EFFEKT`, `PERSPEKTIV`, `SPREDNING` | Not started |
| `06_konklusjon.tex` | 6. Konklusjon | Direct answers to FS1 & FS2, theoretical & practical implications for knowledge-intensive firms, limitations, and avenues for further research | FS1, FS2 | All | Not started |
| `99_vedlegg.tex` | Vedlegg | Anonymized interview guides, Sikt approval reference, coding overview (never raw data or identifiable info) | — | `METODE`, `ETIKK` | Not started |

## Red-Thread Checkpoints

1. Every theory subsection in Chapter 2 must actively inform either the interview guide (Chapter 3) or the discussion (Chapter 5)—cut unused theory.
2. Chapter 4 (Empiri) should clearly separate empirical observations from theoretical interpretation (Chapter 5), or explicitly justify a combined analysis format if chosen later.
3. Secondary sources (E24 / DNB & Nordea official statements) serve as contrast/context for corporate rationale, never as substitutes for primary interview data.
