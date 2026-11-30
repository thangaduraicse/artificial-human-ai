# Codex Project Instructions — Artificial Human AI Platform

## Mandatory context

Before acting, read `docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md`. It is the product requirements source of truth. Also read the root `CLAUDE.md` for the project invariants and working rules.

## Non-negotiable architecture

- Every AI individual has a small, persistent individual brain and private state.
- All individuals access one logical, versioned and governed Shared Brain.
- The Shared Brain does not merge identities or expose private memory.
- A persona prompt, role label, agent file or vector store alone does not satisfy the individual-brain requirement.
- Body, senses, needs, environment, society and lifecycle are connected subsystems.
- CPU-only execution is required for the core MVP; GPU support is optional.

## Engineering rules

- Do not begin a major implementation until the relevant requirements, architecture decision and acceptance tests are approved.
- Reference requirement IDs in commits, pull requests and implementation plans.
- Write or update tests for every behaviour change.
- Run relevant unit, integration, security/privacy and performance tests.
- Record CPU/RAM measurements for changes affecting model inference, memory or population scale.
- Keep personal memory, shared knowledge, model weights, inherited traits, configuration and audit data in separate typed boundaries.
- Use least privilege, sandbox external tools and prevent unbounded entity creation.
- Do not allow agents to alter safety rules, production permissions or shared model weights without approval.
- Do not claim consciousness, subjective emotion, biological life or real-world environmental control.
- Record architectural decisions in `docs/decisions/` and update requirement traceability.
- Never invent test results or research references.

## Definition of done

A task is complete only when its acceptance criteria pass, tests have actually been run, security/data-boundary implications have been reviewed, relevant CPU benchmarks have been recorded where applicable, and documentation/traceability have been updated.
