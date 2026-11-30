# Domain research

**Architecture this research serves:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.

## The 31 approved domains

neuroscience · cognitive-science · psychology · biology · human-development · language · literacy · mathematics · physics · chemistry · geography · earth-sciences · history · archaeology · anthropology · tamil-culture · world-cultures · philosophy · religion · mythology · literature · storytelling · arts · music · sociology · economics · politics · law · computer-science · engineering · professional-knowledge

A new domain is added only when a research question cannot be owned by any existing domain, and only with founder approval. Each domain has a `README.md` giving its scope, research questions, evidence requirements, relationship to the product and research employees.

## Domain research schema

Every domain uses the same six subfolders. **A subfolder is created only when it receives content**; `tools/validate_repo.py` rejects any other subfolder name.

| Subfolder | Holds | Admission rule |
|---|---|---|
| `primary-sources/` | One bibliographic and provenance record per source — **not the paper itself** | Has all eleven fields below |
| `notes/` | Research notes in the master Appendix B format | Cites source records |
| `verified-evidence/` | Claims checked by the source verifier (R003), with verification level | Verified by someone other than the author |
| `conflicting-findings/` | Disagreements between sources or domains | States both sides without resolving by preference |
| `hypotheses/` | Testable hypotheses | States what would disconfirm it |
| `synthesis/` | What the domain currently supports | Built from verified evidence only; evidence status on every statement |

## Source record fields

Title · Authors · Publication date · DOI or official URL · Publisher · Source type · Licence and access status · Verification status · Related research question · Evidence quality · Relevant product requirement IDs.

Copyrighted papers and bulk downloads are never committed. Local copies go in a `files/` or `downloads/` folder, which git ignores.

## Cross-domain work

- `research/literature-notes/` — cross-domain literature index and synthesis.
- `research/hypotheses/` — cross-domain hypotheses and index.
- `research/experiments/` — cross-domain experiment records.
- `research/datasets-register.md` — central dataset registry.
- `research/organization/` — the research organization: registry, protocols, workflows, governance, matrices, queue.
- `research/templates/` — templates for every research output.
- `research/assignments/` — one folder per authorized assignment.
- `research/programs/` — long-term research programmes.

The existing literature map from Phase 0 is `docs/RESEARCH_REGISTER.md`.
