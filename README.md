# v2027_master_workflow

Personal agentic workflow repository (Sebastian Østby) for the V2027 master's thesis in **Ledelse av teknologi (`ØAMLT` / `BMLT5000`)** at NTNU Handelshøyskolen (co-authored with Fredrik Strande Bruun; supervised by Daniel Adrian Casoinic):

> **Working Title**: *Når er fysisk tilstedeværelse på kontoret nødvendig? En kvalitativ studie av ledelse og samarbeid i gjennomdigitaliserte kunnskapsbedrifter*

## Dual-Repository Layout

- **This repo (`v2027_master_workflow`)**: Sebastian's personal GitHub-tracked workspace for planning, deep research notes, empirical prep & anonymized coding, review checklists/logs, reusable prompts, read-only audit scripts, and Antigravity customizations (`AGENTS.md`, `.agents/skills/`).
- **`v2027_master_core/` (gitignored here)**: Separate Git-synced **Overleaf** repository shared with Fredrik holding the actual LaTeX thesis source (compiled exclusively on Overleaf), `references.bib`, source PDFs, figures, `masteravtale/`, `prosjektskisse/`, and `example_submissions/`.

See [AGENTS.md](./AGENTS.md) for the full project context, repository boundaries, Overleaf sync rules, and Sikt privacy rules.

## Directory Map

```text
v2027_master_workflow/
├── AGENTS.md                 # Persistent agent context & rules (auto-loaded)
├── .agents/skills/           # Reusable multi-step agent skills (progressive disclosure)
├── planning/                 # Roadmap, working outline, decision log, meeting notes
├── research/                 # Search log, deep reading notes, thematic synthesis
├── empirical/                # Sikt checklist, interview guide drafts, anonymized codebook
├── reviews/                  # Review checklists (chapter, LaTeX/APA 7, Sikt) & dated logs
├── prompts/                  # Reusable ad-hoc prompt templates
├── scripts/                  # Read-only Python 3 health & audit scripts
└── v2027_master_core/        # [GITIGNORED] Separate Overleaf Git repository
```

## Quick Commands

```bash
# Check dual-repo git state and verify .gitignore / privacy boundaries
python3 scripts/repo_status.py

# Run a strictly read-only integrity audit of v2027_master_core/
python3 scripts/audit_core.py
```

## Important Privacy Note (Sikt / GDPR)

Never store raw audio/video recordings, un-anonymized transcripts, linkage keys (*koblingsnøkkel*), or signed consent forms in either repository. Keep identifiable data exclusively in NTNU-approved secure storage.
