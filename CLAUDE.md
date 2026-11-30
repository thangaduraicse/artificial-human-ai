# Artificial Human AI Platform — project instructions

@AGENTS.md

Claude Code is the tool for the whole project: research, specification, review and, after founder approval, implementation. `AGENTS.md`, imported above, is the short tool-neutral entry point; the detailed rules load automatically from `.claude/rules/`.

## Vision

A CPU-first simulation platform of persistent AI individuals who learn, remember, collaborate and develop in a simulated world. It is a research programme built in gated stages. Current stage: Phase 0, no product code.

## Two-brain invariant — never lose this

1. One independent individual brain per AI entity, with private identity, memory and state.
2. One Shared Brain for the whole population, versioned and governed.
3. Body, physiology, senses and environment are connected subsystems, not a third brain.
4. The Shared Brain never merges individuals, overwrites their memories or exposes private memory.
5. A persona prompt, agent file, vector database or role label is not an individual brain.

## Master requirements

`docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md` (v0.3) is the source of truth. Read the relevant requirement IDs before any task. Never shorten, reinterpret or edit it without a founder-approved, versioned amendment.

## Research governance

- Follow `.claude/rules/research-integrity.md`, `.claude/rules/security.md`, `.claude/rules/traceability.md` and `.claude/rules/engineering.md`.
- Research is organized in `research/` (see `research/domains/README.md`).
- Implementation starts only after founder approval, and whoever implements a change does not approve its evidence.

## Agent delegation

- 100 research employees are defined in `.claude/agents/` (R001–R100); the index is `research/organization/AGENT_REGISTRY.md`. The roster, divisions, cohort, reporting structure, permissions and review eligibility were **approved by the founder** on 2026-11-30 (decision EO-1); changes need a founder decision.
- Delegate to the smallest set that the task needs. Never launch all of them. A sprint has at most eight active specialists.
- The employees are defined as one collaborating organization. The collaboration process is documented and has not yet been demonstrated on a real assignment. Consultation, review, disagreement and approval follow `research/organization/EMPLOYEE_COLLABORATION_PROTOCOL.md` and `research/organization/RESEARCH_WORKFLOW.md`.
- **No research is authorized at present.** Research starts only on a founder-authorized assignment in `research/organization/RESEARCH_QUEUE.md`.
- Initial cohort: R001 orchestrator, R002 librarian, R003 source verifier, R004 methodology auditor, R011 cognitive science, R034 human development, R060 Tamil language and culture, R088 computer science.
- Claims go to R003 and designs to R004 before they are reported. No agent approves its own evidence.

## Evidence requirements

- No citation from memory; every source has a verified source record.
- Separate established findings, contested theories, hypotheses and speculation.
- Never report an estimate, a smoke test or someone else's figure as a measured result. Never report a test as passed unless it was run and observed.
- Never claim consciousness, subjective feeling, biological life, human-equivalent intelligence or real-world control.

## Decision approval

- The founder decides. Decisions are recorded in `docs/decisions/DECISION_LOG.md` and in ADRs.
- Do not create ADR-0002 before the benchmark evidence supports a model decision. Provisional thresholds stay provisional.
- Explicit founder approval is required for: external financial transactions, physical systems, production deployment, creating uncontrolled entities, changing safety policy, deleting user data, modifying shared model weights, and any commit, push or history rewrite.

## Development boundaries

- No product implementation before the founder approves the architecture and acceptance criteria for the phase.
- A clarified later-phase requirement is not permission to start that phase.
- Run `python3 tools/validate_repo.py` before reporting any change, and report its output as it is.
