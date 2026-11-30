# Computer Science

**Path:** `research/domains/computer-science/` · **Status:** NOT STARTED — no research content yet. Nothing below is a finding.

## Purpose

To establish, from verified sources, what this field supports that is relevant to the Artificial Human AI Platform, and to say plainly where the evidence is contested or absent.

## Scope

Local inference, learning systems, cognitive and memory architectures, evaluation, security and safety.

## Research questions

Questions to be addressed when research is authorized:

1. Which model and runtime meet measured needs?
2. Which mechanism gives durable learning?
3. Which guarantees are structural?

## Knowledge boundaries

This domain establishes what its own literature supports. It does not decide product requirements, does not speak for neighbouring domains, and hands questions outside its scope to the owning domain through a consultation request.

## Research employees

- R056 Simulation Science Researcher
- R088 Computer Science Researcher — Local Inference and Learning Systems — initial cohort
- R089 Cognitive Architectures Researcher
- R090 Agent Memory Systems Researcher
- R091 Multi-Agent Systems Researcher
- R092 Evaluation and Benchmarking Researcher
- R093 Continual Learning and Adaptation Researcher
- R094 Knowledge Representation Researcher
- R095 World Simulation Engineering Researcher
- R097 Security and Privacy Researcher
- R098 AI Safety and Controlled Autonomy Researcher
- R099 Data Governance and Licensing Researcher

## Collaboration partners and research dependencies

Work in this domain usually needs input from these domains (potential dependencies, confirmed per assignment):

- `research/domains/cognitive-science/` — R011, R014, R015, R016
- `research/domains/engineering/` — R095, R096, R100
- `research/domains/mathematics/` — R049
- `research/domains/law/` — R082, R099
- `research/domains/philosophy/` — R021, R065, R066

Any of the 100 employees may be consulted when a question requires it; see `research/organization/collaboration_matrix.json`.

## Evidence requirements

Report measurements with their conditions; an estimate or smoke test is not a result.

All domains also follow `.claude/rules/research-integrity.md`: every claim has a verified source record, evidence status is marked on every statement, and competing findings are recorded. Scientific evidence, historical facts, cultural accounts, oral traditions, beliefs, mythology, fiction, computational hypotheses, experimental observations and founder decisions are labelled as different kinds of statement.

## Research deliverables

Source records, research notes, verified evidence, records of conflicting findings, hypotheses and syntheses, using the templates in `research/templates/`, with consultation and review records for each assignment.

## Relationship to the product

Informs CPU (CPU-M-001 … CPU-M-006), Shared Brain (SBR-001 … SBR-012), safety (SAFE-001 … SAFE-012) and data (DATA-001 … DATA-010).

Nothing in this domain is a product requirement or Shared Brain knowledge until it passes the research-to-product path in `research/organization/RESEARCH_GOVERNANCE.md` and the founder approves it.

## Related requirements and specifications

Requirement IDs are named above and traced in `docs/REQUIREMENTS_TRACEABILITY.md`. Related specifications: `docs/ARCHITECTURE_OVERVIEW.md`; `docs/SECURITY_AND_SAFETY.md`; `docs/CPU_BENCHMARK_PLAN.md`.

## Human review requirements

The independent human reviewer checks benchmark evidence and security conclusions before a gate.

## Content structure

Subfolders are created only when they receive content. The permitted subfolders are defined once in `research/domains/README.md`:

`primary-sources/` · `notes/` · `verified-evidence/` · `conflicting-findings/` · `hypotheses/` · `synthesis/`
