# Neuroscience

**Path:** `research/domains/neuroscience/` · **Status:** NOT STARTED — no research content yet. Nothing below is a finding.

## Purpose

To establish, from verified sources, what this field supports that is relevant to the Artificial Human AI Platform, and to say plainly where the evidence is contested or absent.

## Scope

Systems and cognitive neuroscience relevant to memory, attention, affect, sleep and embodiment.

## Research questions

Questions to be addressed when research is authorized:

1. Which neural findings constrain the design and which only inspire it?
2. What is the evidence quality behind each brain-inspired term?
3. Where do leading theories disagree?

## Knowledge boundaries

This domain establishes what its own literature supports. It does not decide product requirements, does not speak for neighbouring domains, and hands questions outside its scope to the owning domain through a consultation request.

## Research employees

- R012 Neuroscience Researcher
- R014 Memory Systems Researcher
- R016 Perception and Multisensory Researcher
- R021 Consciousness Studies Researcher
- R022 Sleep and Consolidation Researcher
- R027 Interoception and Embodiment Researcher
- R033 Sensory Physiology Researcher

## Collaboration partners and research dependencies

Work in this domain usually needs input from these domains (potential dependencies, confirmed per assignment):

- `research/domains/cognitive-science/` — R011, R014, R015, R016
- `research/domains/psychology/` — R013, R017, R018, R019
- `research/domains/biology/` — R025, R026, R027, R028
- `research/domains/philosophy/` — R021, R065, R066

Any of the 100 employees may be consulted when a question requires it; see `research/organization/collaboration_matrix.json`.

## Evidence requirements

Record species, sample size and method for every finding; rodent and clinical findings are not general human laws.

All domains also follow `.claude/rules/research-integrity.md`: every claim has a verified source record, evidence status is marked on every statement, and competing findings are recorded. Scientific evidence, historical facts, cultural accounts, oral traditions, beliefs, mythology, fiction, computational hypotheses, experimental observations and founder decisions are labelled as different kinds of statement.

## Research deliverables

Source records, research notes, verified evidence, records of conflicting findings, hypotheses and syntheses, using the templates in `research/templates/`, with consultation and review records for each assignment.

## Relationship to the product

Informs operational definitions (INV-009) and research tracks RTRK-002 and RTRK-004. The platform is not a model of the brain.

Nothing in this domain is a product requirement or Shared Brain knowledge until it passes the research-to-product path in `research/organization/RESEARCH_GOVERNANCE.md` and the founder approves it.

## Related requirements and specifications

Requirement IDs are named above and traced in `docs/REQUIREMENTS_TRACEABILITY.md`. Related specifications: `docs/ARCHITECTURE_OVERVIEW.md`.

## Human review requirements

The independent human reviewer checks any claim that a design is justified by a neural finding.

## Content structure

Subfolders are created only when they receive content. The permitted subfolders are defined once in `research/domains/README.md`:

`primary-sources/` · `notes/` · `verified-evidence/` · `conflicting-findings/` · `hypotheses/` · `synthesis/`
