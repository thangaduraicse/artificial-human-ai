# Artificial Human AI Platform

A research programme to build a CPU-first simulation platform in which persistent AI individuals learn, remember, collaborate and develop in a simulated world.

**Stage: Phase 0 — research, feasibility and architecture. There is no product code yet, and Gate 0 has not been passed.**

## What this is, and what it is not

The platform simulates individuals. It does not claim, and no part of this repository claims, artificial consciousness, subjective feeling, biological life or human-equivalent intelligence. Simulated weather, hazards, economy and time control are simulations and affect nothing real. The shared language model is pretrained: where the project speaks of an individual learning or developing, it means a measured, durable change in that individual's own state, never first-time acquisition of what the model already holds.

## The two-brain architecture

1. **One independent individual brain per AI entity** — its own cognitive state, private typed memory, goals, decision history, learning state and identity, run by its own controller.
2. **One Shared Brain for the whole population** — a common, versioned, governed cognitive resource: one local language model, shared capabilities and validated shared knowledge.

Body, physiology, senses and the simulated environment are separate connected subsystems. They are not a third brain. The Shared Brain never merges individuals and never makes private memory public. The first prototype is to demonstrate Brain A, Brain B and one Shared Brain, on CPU only.

## Research mission

Every human-inspired capability is to be grounded in verified scientific evidence, given an operational definition and a test, and labelled as established, contested, hypothesis or speculation. The research organization has 100 defined AI research employees (R001–R100) across ten divisions and 31 research domains; a small cohort works at a time. Every source is recorded and independently verified, and negative results are reported.

## Repository map

| Path | Contents |
|---|---|
| `docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md` | **Source of truth.** Master requirements v0.3 |
| `docs/REQUIREMENTS_TRACEABILITY.md` | One row per requirement ID |
| `docs/decisions/` | Founder decision log and architecture decision records |
| `docs/ARCHITECTURE_OVERVIEW.md` | Architecture alternatives and the approved direction |
| `docs/DATA_AND_MEMORY_MODEL.md`, `docs/SECURITY_AND_SAFETY.md` | Data, memory, safety and controlled-autonomy specifications |
| `docs/specifications/` | Term registry and the Phase 1 interface specification |
| `docs/ROADMAP.md`, `docs/RISKS_AND_DEPENDENCIES.md` | Phases, gates, experiments, risks |
| `docs/reviews/` | Phase 0 architect review and the independent reviewer charter |
| `docs/RESEARCH_REGISTER.md` | Phase 0 literature map with verification levels |
| `docs/archive/` | Historical versions, kept unchanged as evidence |
| `requirements/acceptance-tests/` | Acceptance tests; numeric thresholds are provisional |
| `research/organization/` | Employee registry and research backlog |
| `research/domains/` | The 31 research domains |
| `research/literature-notes/`, `research/hypotheses/`, `research/experiments/` | Cross-domain research |
| `research/datasets-register.md` | Every dataset, model file and task set in use |
| `benchmarks/` | CPU benchmark harness and raw results |
| `tools/validate_repo.py` | Repository consistency checks |
| `.claude/` | Claude Code configuration: research employees, rules, skills, settings |
| `CLAUDE.md` | Project instructions for Claude Code, the tool used for the whole project |

## Current state

- Architecture direction, the definition of learning, timeline and deletion rules are approved by the founder (ADR-0001, 0005, 0006, 0007).
- The CPU benchmark is in progress. No model, runtime or reference machine has been selected.
- Acceptance thresholds are provisional. No independent reviewer has been appointed yet.
- Open items are listed at the end of `docs/decisions/DECISION_LOG.md`.

## Contributing

1. Read the master requirements and the decision log first.
2. Cite requirement IDs in every change. Architecture changes need an ADR (`docs/decisions/ADR-template.md`); the founder decides.
3. Research follows `.claude/rules/research-integrity.md`: no citation without a verified source record.
4. Run `python3 tools/validate_repo.py` and include its output with your change.
5. Do not edit `docs/archive/`, raw benchmark results, or provisional thresholds.
6. No product implementation starts before the founder approves the phase.
7. Nobody approves their own evidence.
