# Engineering instructions — Artificial Human AI Platform

This file exists so that any coding agent that reads a root instruction file of this name, including Codex, starts from the same rules as Claude Code. It deliberately holds no rules of its own: the rules are kept once, as plain Markdown, in the files listed below.

**Toolchain status:** Claude Code is the current working toolchain (founder decision of 2026-11-30, decision-log entry RO-13). Whether Codex is also an approved tool is an open founder decision; this file neither approves nor rejects it. Any tool that is used follows the same files. Compatibility with Codex at run time has not been tested.

## Read first

1. `docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md` — the requirements source of truth.
2. `docs/decisions/DECISION_LOG.md` — founder decisions, which take precedence where they are later than the master document.
3. `.claude/rules/engineering.md` — engineering rules and the definition of done.
4. `.claude/rules/traceability.md` — requirement IDs, decisions, development boundary.
5. `.claude/rules/security.md` — untrusted content, protected data, no commit or push without instruction.
6. `.claude/rules/research-integrity.md` — evidence and claims.

## Invariants that no tool may break

- Two brains: one independent individual brain per AI entity and one Shared Brain for the whole population. Body, senses and environment are connected subsystems, not a third brain.
- CPU-only execution for the core.
- No product implementation before the founder approves the phase. None is approved at present.
- No claim of consciousness, subjective feeling, biological life, human-equivalent intelligence or real-world control.
- Whoever implements a change does not approve its evidence.
