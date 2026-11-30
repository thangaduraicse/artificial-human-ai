# Research Workflow

**Document ID:** AHAP-ORG-WORKFLOW · **Date:** 2026-11-30
**Architecture this organization serves:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Status of research:** no research assignment has been authorized. This document describes a prepared structure and a documented process; it records no finding and demonstrates no operation. EMPLOYEE ORGANIZATION STATUS: APPROVED BY THE FOUNDER (2026-11-30, decision EO-1).

How an assignment moves through the organization. Nothing here runs until the founder authorizes an assignment.

| Step | What happens | Who | Written to |
|---|---|---|---|
| 1 | The founder authorizes a research assignment | founder | `research/organization/RESEARCH_QUEUE.md` |
| 2 | Scope and research questions are fixed | R001 | the assignment file in `research/assignments/<assignment-id>/` |
| 3 | Relevant employees are identified from the collaboration matrix | R001 | assignment; collaboration record |
| 4 | Primary specialists receive the assignment | R001 delegates | — |
| 5 | Primary specialists identify missing expertise | authors | consultation requests |
| 6 | Requests are routed to the employees named | R001 | `collaboration/` |
| 7 | Requested employees respond with evidence, analysis, limitations or questions | responders | the same consultation files |
| 8 | Primary specialists integrate the responses | authors | notes and draft synthesis in the domain folders |
| 9 | Sources are verified and the method audited | R003, R004 (or substitutes where they are authors) | verification and audit records |
| 10 | Independent reviewers challenge the synthesis | an employee outside the work | review record |
| 11 | Disagreements are documented | all | disagreement records |
| 12 | Workflow problems are resolved — not scientific disagreements | R001 | collaboration record |
| 13 | The evidence-based synthesis is prepared | synthesis author | `synthesis/` |
| 14 | Founder approval is requested where required | R001 | approval request |


**Capability status.** This is a documented process. It has not been exercised on a real assignment; see `research/organization/EMPLOYEE_COLLABORATION_PROTOCOL.md` §9.

## Identifiers

| Thing | Format |
|---|---|
| Research assignment | `RA-0001` |
| Consultation | `COL-0001-0001` (assignment number, sequence) |
| Research output | `RES-0001-0001` |
| Disagreement | `DIS-0001-0001` |
| Review | `REV-0001-0001` |
| Source record | `SRC-<domain>-0001` |

## Folders

```text
research/assignments/<assignment-id>/
    ASSIGNMENT.md
    COLLABORATION_RECORD.md
    collaboration/      consultation requests and responses
    reviews/            source verification, methodology audit, independent review
    disagreements/
research/domains/<domain>/   source records, notes, verified evidence, conflicts, hypotheses, synthesis
```

## Sprint rule

At most eight employees are active in a sprint. All 100 are available; they are never all started at once.

## What the orchestrator may and may not do

It assigns, routes, tracks deadlines, records and escalates. It does not decide which scientific position is right, does not edit a specialist's finding, and does not act as an independent reviewer.
