# Traceability and decision approval

1. **Source of truth:** `docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md`. Do not edit it without a founder-approved, versioned amendment.
2. **Every task cites requirement IDs.** Three ID families must not be confused: master requirement IDs (for example `MEM-001`), founder-decision requirements (`FDR-001` … ), and decision labels (`D1`–`D8`, `FD-001` … for founder decisions; `MD-01` … `MD-14` for the open decisions listed in master §29).
3. **The matrix** `docs/REQUIREMENTS_TRACEABILITY.md` has exactly one row per requirement ID. Acceptance tests are in `requirements/acceptance-tests/ACCEPTANCE_TESTS.md`.
4. **Decisions** are recorded in `docs/decisions/DECISION_LOG.md` (append-only) and in ADRs (`docs/decisions/ADR-template.md`). An agent proposes; the founder decides.
5. **Blocked or not yet due:** ADR-0002 (model and runtime) waits for the complete benchmark; ADR-0003, ADR-0004 and ADR-0008 are not yet due. Do not create them early.
6. **Provisional thresholds stay provisional** until the founder approves them. Do not change them.
7. **Two-brain invariant:** one independent individual brain per entity, one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain. State it in every design document.
8. **Run `python3 tools/validate_repo.py` before reporting any change to documents, agents or structure**, and report its output as it is.
9. **Development boundary:** no product implementation before the founder approves the architecture and acceptance criteria for the phase. Clarified requirements for a later phase are not permission to start it.

## Workflow for each task

1. Read the relevant requirement IDs.
2. State assumptions and unresolved questions.
3. Propose a testable approach; for a major decision compare at least two alternatives.
4. Identify data boundaries, privacy and safety impacts, and CPU implications.
5. Define acceptance tests before implementation.
6. Make the smallest change that satisfies the approved scope.
7. Run the relevant checks and report exact results.
8. Update documentation, ADRs and requirement traceability.
