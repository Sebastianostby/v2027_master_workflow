---
name: interview-prep-and-coding
description: >-
  Use this skill when the user asks to design or refine semi-structured interview guides,
  prepare Sikt privacy documentation, build thematic coding frameworks, or analyze anonymized
  qualitative findings comparing managers vs. employees and DNB vs. Nordea.
---

# Qualitative Interview Prep & Thematic Coding Workflow

Supports qualitative fieldwork design and hybrid deductive + inductive thematic analysis under strict Sikt/GDPR compliance.

## Hard Privacy Guardrail (Check First)
- **STOP immediately** if the user pastes or points to raw audio, un-anonymized transcripts, real informant names, contact info, linkage keys (*koblingsnøkkel*), or signed consent forms inside either Git repository.
- Never write identifiable personal data to any file in `v2027_master_workflow/` or `v2027_master_core/`.
- Review `empirical/README.md` and `reviews/checklists/sikt_anonymization.md` whenever handling interview material.

## Workflow A — Interview Guide Design (`empirical/interview_guides/`)

1. Read `empirical/interview_guides/README.md`, `planning/outline.md`, and `empirical/coding/codebook.md`.
2. Build **paired guides** (managers with personnel responsibility vs. employees) covering identical core themes so perspectives are directly comparable:
   - Background & role context (non-identifying)
   - Experience of WFH before and after Oct 2026 policy changes
   - Perceived official vs. underlying drivers for office return (FS1)
   - Task-by-task assessment of what genuinely requires physical presence vs. digital work (FS2)
   - Productivity, focus (*arbeidsro*), collaboration, onboarding, and culture
   - Psychological contract, trust, autonomy, proximity bias, and middle-manager discretion
   - Effects on wellbeing, retention, and view of employer / industry spread
3. Ensure neutral, open-ended Norwegian Bokmål phrasing with concrete follow-up probes (*oppfølgingsspørsmål*), and target a 45–60 minute runtime.
4. Cross-check every question against FS1, FS2, and theoretical constructs in `research/synthesis/thematic_map.md`.

## Workflow B — Anonymized Thematic Coding (`empirical/coding/`)

1. Work **only** with fully de-identified transcripts/excerpts tagged with opaque IDs (`DNB-L1`, `DNB-A1`, `NOR-L1`, `NOR-A1`, or generalized equivalents).
2. Apply deductive starter codes from `empirical/coding/codebook.md` while explicitly surfacing emergent inductive codes (`IND-XX`).
3. Maintain systematic comparison tables across:
   - **Managers vs. Employees** (agreement, divergence, blind spots)
   - **DNB vs. Nordea** (policy framing, timing, lived reception)
   - **Primary interview data vs. Secondary official statements** (`biehl2026a`, `biehl2026b`)
4. Before transferring any quotes or summaries into `v2027_master_core/`, run the full `reviews/checklists/sikt_anonymization.md` check.
