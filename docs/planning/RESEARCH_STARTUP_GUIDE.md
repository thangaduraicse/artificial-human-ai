# Research Startup Guide

**Date:** 2026-11-30 · **For:** the founder
**Architecture:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.

The research organization is prepared. **No research has been authorized.** This guide says how to start it.

## 1. Before the first assignment

| Check | How |
|---|---|
| The repository is consistent | `python3 tools/validate_repo.py` and `python3 tools/validate_research_readiness.py` both report all checks passed |
| Claude Code sees the organization | In an interactive session run `/agents`; R001–R100 should be listed. Run `/memory`; `CLAUDE.md`, `AGENTS.md` and the four files in `.claude/rules/` should be listed |
| Open founder decisions | The end of `docs/decisions/DECISION_LOG.md` |
| Human reviewers | None is appointed. An independent human reviewer is needed before any gate; a cultural reviewer before any cultural material is accepted |

## 2. Authorizing an assignment

1. Choose a question. A proposed first assignment is in `docs/planning/NEXT_EXECUTION_PROMPT.md`; candidates are in `research/organization/RESEARCH_CANDIDATE_BACKLOG.md`.
2. Tell Claude Code, in your own words, that you authorize it — for example: "I authorize research assignment RA-0001 as written in the next execution prompt."
3. The authorization is recorded in `docs/decisions/DECISION_LOG.md` and the assignment's status in `research/organization/RESEARCH_QUEUE.md` changes to AUTHORIZED. Nothing starts without this step.

## 3. What happens next

| Step | Who | What you will see |
|---|---|---|
| The assignment is written from the template | R001, the orchestrator | `research/assignments/<assignment-id>/ASSIGNMENT.md` with scope, specialists, reviewers and acceptance criteria |
| Specialists are selected | R001, from `research/organization/collaboration_matrix.json` | Named in the assignment; at most eight active at once |
| Specialists work | the assigned employees | Source records, notes and evidence under `research/domains/` |
| Specialists consult colleagues | any employee, routed by R001 | Consultation files in the assignment's `collaboration/` folder |
| Sources are verified, method audited | R003 and R004, or substitutes where they are authors | Records in the assignment's `reviews/` folder |
| Synthesis | the synthesis author | A dated synthesis with evidence status on every statement |
| Independent review | an employee outside the work, then the human reviewer where required | A written finding: accepted, accepted with conditions, not accepted |
| Disagreements | all parties | Recorded with both positions; resolved by evidence or left documented |
| Approval request | R001 | What is asked, evidence, review result, open disagreements, what was not checked, options |

## 4. How collaboration works in practice

Employees are Claude Code subagents. They do not hold open conversations with each other. One employee writes a consultation request into the assignment folder; the orchestrator starts the employee who should answer; the answer is written beside the question. The repository is the shared record, so you can read every exchange. Only the orchestrator can start employees, which keeps consultations visible and bounded. There is no automatic routing: it is done in each session.

## 5. What you decide

- Whether to authorize, stop or redirect an assignment.
- Whether a result becomes a requirement, an ADR, a test or Shared Brain knowledge. None of these happens automatically: see `research/organization/RESEARCH_GOVERNANCE.md` §4.
- Any change to the roster, thresholds, architecture, models, hardware or safety policy.

The steps are in `research/organization/FOUNDER_APPROVAL_WORKFLOW.md`.

## 6. What the organization will not do without you

Start research; start a research programme; treat consensus as evidence; let an employee review its own work; let an AI employee stand in for a human cultural, legal, medical or independent reviewer; change a provisional threshold; select a model or a machine; begin implementation; commit or push.

## 7. Stopping

Tell Claude Code to stop. Running employees are stopped, the assignment's status becomes STOPPED, and whatever was written stays on the record, marked unverified.
