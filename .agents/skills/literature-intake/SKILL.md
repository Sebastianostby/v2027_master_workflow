---
name: literature-intake
description: >-
  Use this skill when the user asks to process, read, summarize, verify, or add an academic paper,
  news article, or reference for the thesis, or to audit/update `research/notes/`, `research/synthesis/thematic_map.md`,
  `v2027_master_core/sources/references.bib`, or `litteraturmatrise.md`.
---

# Literature Intake & Verification Workflow

Structured procedure for turning raw PDFs or newly discovered papers into verified, APA 7-compliant thesis knowledge without hallucinated claims.

## Steps

1. **Locate and verify the source file**:
   - Academic PDFs belong in `v2027_master_core/sources/academic/<firstauthor><year>.pdf` (lowercase, no spaces/special characters, per `LES_MEG.md`).
   - Online/news PDFs belong in `v2027_master_core/sources/online/`.
   - Confirm the PDF is the **actual full article** (not an erratum/correction, preview, or broken download).

2. **Read the primary source directly**:
   - Use `read_file` with `DocumentOptions` (`ContentLayers: ["page_text"]`) to read the PDF pages directly—never rely solely on `litteraturmatrise.md` draft summaries or memory.
   - Extract exact metadata: authors (check middle names/special characters), publication year, title, journal, volume, issue, pages/article number, and DOI/URL.

3. **Create or update the deep reading note (outer repo)**:
   - Write to `research/notes/<citekey>.md` using `research/notes/TEMPLATE.md`.
   - Record verified findings with exact page numbers, 2–3 verbatim quotes with page numbers, methodological weaknesses, and transferability to Norwegian banking/finance (DNB & Nordea).
   - Tag using the 6 thesis codes: `DRIVERE`, `EFFEKT`, `PERSPEKTIV`, `SPREDNING`, `METODE`, `ETIKK`.
   - Mark `STATUS: UTKAST – ikke kontrollert` until a human author confirms the reading.

4. **Update synthesis & search log (outer repo)**:
   - Add relevant insights to `research/synthesis/thematic_map.md`.
   - Record how the source was found in `research/search_log.md`.

5. **Prepare core repo updates (only apply to `v2027_master_core/` when approved)**:
   - Draft the BibLaTeX entry for `v2027_master_core/sources/references.bib`:
     - Protect acronyms/proper nouns with `{...}` (e.g., `{DNB}`, `{HR}`, `{RTO}`).
     - Avoid parentheses inside `author` fields (breaks BibLaTeX APA rendering).
     - Include `year` or `date` (or handle undated online sources carefully for Norwegian `u.å.`).
   - Draft the concise (~5-line) matrix entry for `v2027_master_core/sources/litteraturmatrise.md` using accurate `sources/academic/...` or `sources/online/...` paths.

6. **Validate**:
   Run `python3 scripts/audit_core.py` to verify PDF-to-`.bib`-to-matrix consistency.
