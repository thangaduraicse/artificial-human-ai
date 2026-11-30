# Cognitive Science

**Path:** `research/domains/cognitive-science/` · **Status:** NOT STARTED — no research content yet. Nothing below is a finding.

## Purpose

To establish, from verified sources, what this field supports that is relevant to the Artificial Human AI Platform, and to say plainly where the evidence is contested or absent.

## Scope

Cognitive functions and architectures: attention, working memory, reasoning, planning, metacognition.

## Research questions

Questions to be addressed when research is authorized:

1. Which cognitive functions have testable operational definitions?
2. Which architecture assumptions are contested?
3. What do working-memory limits imply?

## Knowledge boundaries

This domain establishes what its own literature supports. It does not decide product requirements, does not speak for neighbouring domains, and hands questions outside its scope to the owning domain through a consultation request.

## Research employees

- R011 Cognitive Science Researcher — initial cohort
- R014 Memory Systems Researcher
- R015 Attention and Executive Function Researcher
- R016 Perception and Multisensory Researcher
- R020 Social Cognition Researcher
- R024 Metacognition and Self-Model Researcher
- R089 Cognitive Architectures Researcher

## Collaboration partners and research dependencies

Work in this domain usually needs input from these domains (potential dependencies, confirmed per assignment):

- `research/domains/neuroscience/` — R012, R014, R016, R021
- `research/domains/psychology/` — R013, R017, R018, R019
- `research/domains/computer-science/` — R056, R088, R089, R090
- `research/domains/language/` — R042, R043, R044, R045
- `research/domains/philosophy/` — R021, R065, R066

Any of the 100 employees may be consulted when a question requires it; see `research/organization/collaboration_matrix.json`.

## Evidence requirements

Prefer meta-analyses and adversarial reviews; record competing theories.

All domains also follow `.claude/rules/research-integrity.md`: every claim has a verified source record, evidence status is marked on every statement, and competing findings are recorded. Scientific evidence, historical facts, cultural accounts, oral traditions, beliefs, mythology, fiction, computational hypotheses, experimental observations and founder decisions are labelled as different kinds of statement.

## Research deliverables

Source records, research notes, verified evidence, records of conflicting findings, hypotheses and syntheses, using the templates in `research/templates/`, with consultation and review records for each assignment.

## Relationship to the product

Informs the individual brain (IBR-001 … IBR-012) and cognition requirements (COG-001 … COG-006, COGF-001 … COGF-020).

Nothing in this domain is a product requirement or Shared Brain knowledge until it passes the research-to-product path in `research/organization/RESEARCH_GOVERNANCE.md` and the founder approves it.

## Related requirements and specifications

Requirement IDs are named above and traced in `docs/REQUIREMENTS_TRACEABILITY.md`. Related specifications: `docs/specifications/TERM_REGISTRY.md`; `docs/ARCHITECTURE_OVERVIEW.md`.

## Human review requirements

The independent human reviewer checks syntheses from this domain at gates; no additional specialist review is required by default.

## Content structure

Subfolders are created only when they receive content. The permitted subfolders are defined once in `research/domains/README.md`:

`primary-sources/` · `notes/` · `verified-evidence/` · `conflicting-findings/` · `hypotheses/` · `synthesis/`
