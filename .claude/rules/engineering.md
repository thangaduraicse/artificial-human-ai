# Engineering rules

These rules apply to every coding agent. They are kept here once; the root `AGENTS.md` points to this file so that any tool reads the same text. Claude Code is the current working toolchain for the whole project, including implementation (founder decision of 2026-11-30). Whether Codex is also an approved tool is an open founder decision.

## Non-negotiable architecture

- Every AI individual has a small, persistent individual brain and private state.
- All individuals access one logical, versioned and governed Shared Brain.
- The Shared Brain does not merge identities or expose private memory.
- A persona prompt, role label, agent file or vector store alone does not satisfy the individual-brain requirement.
- Body, senses, needs, environment, society and lifecycle are connected subsystems, not a third brain.
- CPU-only execution is required for the core MVP; GPU support is optional.

## Rules

- Do not begin a major implementation until the relevant requirements, architecture decision and acceptance tests are approved by the founder. **No implementation is approved at present.**
- Reference requirement IDs in commits, pull requests and implementation plans.
- Write or update tests for every behaviour change, and run the relevant unit, integration, security, privacy and performance tests.
- Record CPU and RAM measurements for changes affecting model inference, memory or population scale.
- Keep personal memory, shared knowledge, model weights, inherited traits, configuration and audit data in separate typed boundaries.
- Use least privilege, sandbox external tools and prevent unbounded entity creation.
- Do not alter safety rules, production permissions or shared model weights without founder approval.
- Record architectural decisions in `docs/decisions/` and update requirement traceability.
- Never invent test results or research references.
- **Model files go in `/tmp/models`**, never under `/home` or in the repository. Download there, record publisher, version, licence and checksum in the manifest file kept beside them, and pass that path to `benchmarks/cpu_baseline.py`. `/tmp` may be cleared on reboot; a model downloaded again is verified against the recorded checksum before use.
- **Author and evaluator stay separate.** Because one tool now does research, implementation and review, whoever implements a change does not sign off its acceptance evidence: evaluation is done in a separate session or by a different person, and gates need the independent human reviewer.

## Definition of done

A task is complete only when its acceptance criteria pass, tests have actually been run, security and data-boundary implications have been reviewed, relevant CPU benchmarks have been recorded, and documentation and traceability have been updated.
