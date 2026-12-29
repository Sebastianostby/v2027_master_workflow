# Sikt & Anonymization Checklist

Run this check before committing any empirical notes, quotes, or chapters to **either** GitHub (`v2027_master_workflow`) or Overleaf (`v2027_master_core`).

## Direct Identifiers
- [ ] Zero informant names, initials, emails, phone numbers, or usernames.
- [ ] Zero names of third parties mentioned by informants (colleagues, managers, clients).

## Indirect Identifiers (High Risk in Named Organizations like DNB & Nordea)
- [ ] No unique or highly specific job titles that narrow down to 1–3 people.
- [ ] No specific sub-department, team, tribe/squad, branch office, or city names if they enable re-identification.
- [ ] No distinctive project names, exact meeting dates, or unique personal anecdotes (e.g., specific family/medical details) that colleagues could recognize.
- [ ] Check whether attributing a quote to `DNB` vs. `Nordea` combined with role (`Leder` vs. `Ansatt`) creates indirect identification risk—if yes, generalize to `Bank A`/`Bank B` or `Leder X`.

## Repository Hygiene
- [ ] No audio/video files, raw transcripts, linkage keys (*koblingsnøkkel*), or signed consent forms exist in either working tree or Git history.
- [ ] `git status` in both repos reviewed before committing/pushing.
