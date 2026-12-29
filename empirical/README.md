# Empirical Workspace (Sikt-Compliant)

Workspace for preparing qualitative fieldwork (interview guides, Sikt compliance tracking) and performing **strictly anonymized** thematic analysis.

## Hard Privacy & Sikt Boundaries

> **CRITICAL**: Never store or commit identifiable personal data in **either** `v2027_master_workflow` (GitHub) **or** `v2027_master_core` (Overleaf).

| Strictly FORBIDDEN in Git / Overleaf | Allowed Here (Anonymized Only) |
| :--- | :--- |
| Audio/video recordings (`*.m4a`, `*.mp3`, `*.wav`, `*.mp4`) | Interview guide templates and versions (`interview_guides/`) |
| Raw, un-anonymized transcripts | Codebook and theme definitions (`coding/codebook.md`) |
| Informant names, emails, phone numbers, LinkedIn URLs | Anonymized theme-by-group matrices and sanitized quotes |
| Linkage keys (*koblingsnøkkel*) | Sikt readiness checklist (`sikt_checklist.md`) |
| Signed consent forms (*signerte samtykkeskjemaer*) | Blank information/consent templates (if needed) |
| Rare job titles, exact unit/team names, or anecdotes that indirectly re-identify someone at DNB or Nordea | Generalized role labels (e.g., *mellomleder*, *seniorrådgiver*, *teknologi/utvikling*) |

Store raw recordings, linkage keys, and un-anonymized transcripts **exclusively** in NTNU-approved secure storage (e.g., NTNU OneDrive / NICE-1 / Nettskjema-diktafon as approved in your Sikt application).

## Anonymized Informant ID Convention (Proposed)

Use consistent opaque IDs once data are fully anonymized:
- `DNB-L1`, `DNB-L2`, ... — Managers (*ledere med personalansvar*), DNB
- `DNB-A1`, `DNB-A2`, ... — Employees (*ordinære ansatte*), DNB
- `NOR-L1`, `NOR-L2`, ... — Managers, Nordea
- `NOR-A1`, `NOR-A2`, ... — Employees, Nordea
- `FIN-L1` / `FIN-A1` — Fallback Norwegian banking/finance firms (if used)

> Note: Even bank attribution (`DNB` vs. `NOR`) should be double-checked against Sikt approval and informant consent before publication; if indirect identification risk is high for a specific quote, generalize further (e.g., *Leder 3* in *Bank A*).
