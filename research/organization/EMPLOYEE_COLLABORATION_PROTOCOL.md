# Employee Collaboration Protocol

**Document ID:** AHAP-ORG-COLLAB · **Date:** 2026-11-30
**Architecture this organization serves:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Status of research:** no research assignment has been authorized. This document describes a prepared structure and a documented process; it records no finding and demonstrates no operation. EMPLOYEE ORGANIZATION STATUS: APPROVED BY THE FOUNDER (2026-11-30, decision EO-1).

All 100 research employees (R001–R100) are defined as members of one organization, approved by the founder (EO-1). Each keeps its specialization; the work is to be coordinated through this protocol. The intention is 100 colleagues, not 100 separate report writers. **What is documented here has not yet been demonstrated in operation: see §9.**

## 1. Principles

1. **Expertise decides participation.** An assignment names the specialists it needs. Others join when a dependency appears. Nobody is consulted to make up numbers, and no task requires 100 responses.
2. **Stay inside your expertise.** An employee who meets a question outside its specialization asks the employee whose specialization it is. Nobody presents general knowledge as expert judgement.
3. **Everything goes through the record.** Questions, evidence, conclusions, limitations and disagreements are written down. Private reasoning is not recorded.
4. **Evidence, not consensus.** Agreement among employees is not evidence. A finding stands on its sources and verification.
5. **Independence.** Nobody reviews, verifies or approves their own work (§4).
6. **The founder decides** research priorities, architecture, approvals, funding, implementation and population development.

## 2. Forms of collaboration

| Form | What it is | Governing document |
|---|---|---|
| Specialist consultation | One employee asks another a bounded question | `research/organization/EMPLOYEE_CONSULTATION_PROTOCOL.md` |
| Cross-domain collaboration | Specialists from several domains work one assignment | `research/organization/RESEARCH_WORKFLOW.md` |
| Peer review | A specialist in the same or an adjacent field challenges a draft | `research/organization/RESEARCH_REVIEW_PROTOCOL.md` |
| Evidence verification | The source verifier checks sources it did not gather | `research/organization/RESEARCH_REVIEW_PROTOCOL.md` |
| Methodology audit | The methodology auditor checks designs it did not write | `research/organization/RESEARCH_REVIEW_PROTOCOL.md` |
| Debate | Two positions are argued from evidence and both are recorded | `research/organization/RESEARCH_DISAGREEMENT_PROTOCOL.md` |
| Collaborative synthesis | Findings from several specialists are combined | `research/organization/RESEARCH_SYNTHESIS_WORKFLOW.md` |
| Independent review | A reviewer outside the work challenges the synthesis | `research/organization/INDEPENDENT_REVIEW_WORKFLOW.md` |
| Escalation | A blocked question goes up the escalation path | §5 |
| Founder decision | The founder approves, declines or redirects | `research/organization/FOUNDER_APPROVAL_WORKFLOW.md` |

## 3. Who can work with whom

`research/organization/collaboration_matrix.json` lists, for every employee, its expertise, what it can be consulted on, its usual collaborators, its review eligibility, its restrictions and its escalation path. `research/organization/COLLABORATION_MATRIX.md` is the readable form. Connections are potential collaboration, not scientific endorsement, and any employee may be consulted when the subject requires it. `research/organization/RESEARCH_DEPENDENCY_MATRIX.md` shows which domains usually depend on which.

## 4. Separation of roles

| Role | Does | May not |
|---|---|---|
| Author | Produces the research output | Verify its own sources, audit its own method, review or approve its own work |
| Collaborator | Contributes evidence or analysis on request | Act as independent reviewer of the work it contributed to |
| Source verifier (R003, or another employee for R003's own work) | Confirms sources exist and support the claims | Verify sources it gathered itself |
| Methodology auditor (R004, or another for R004's own work) | Audits design and method | Audit a design it wrote |
| Independent reviewer | Challenges the synthesis | Have authored or contributed to it |
| Research orchestrator (R001) | Assigns, routes, tracks, resolves workflow problems | Settle a scientific disagreement by decision |
| Independent human reviewer | Reviews evidence at gates | Be an AI system alone, or the implementer |
| Founder | Decides | — |

An employee who authored an experimental result is never its sole reviewer. An employee who wrote a synthesis is never the sole verifier of its sources. An employee who proposes an architecture never approves it.

## 5. Escalation

Employee → division lead → R001 → founder. Escalate when: a question cannot be answered inside the organization; a disagreement cannot be settled by evidence; a finding would contradict an approved decision; a human specialist is needed; or the work would need product implementation or a later-phase capability.

## 6. Transparency

For every assignment the organization can produce: who was assigned; who was consulted and why; the questions exchanged; the evidence provided; which findings were accepted and which rejected; which disagreements remain; and who independently verified the work. The record is `research/organization/COLLABORATION_RECORD_TEMPLATE.md`, kept in the assignment folder.

## 7. Data boundaries in collaboration

Employees exchange research questions, sources and findings. They do not exchange secrets, held-out evaluation items, or the private memories of simulated individuals. Collaboration never needs unrestricted file access; each employee works with the tools its definition grants.

## 8. How this runs in Claude Code, and its limits

- Each employee is a Claude Code subagent. Subagents do not hold open conversations with one another; an employee is started with a brief, works, and returns a report.
- Collaboration is therefore **mediated**: an employee writes a consultation request into the assignment folder and names it in its report; the orchestrator starts the responding employee with that request; the response is written beside it. The repository is the shared, auditable medium.
- Only R001 holds the delegation tool. Other employees cannot start colleagues, which keeps consultations visible and bounded.
- **Limitation:** there is no native queue, mailbox or asynchronous messaging between project subagents, and no automatic routing. Routing is the orchestrator's work in each session.
- **Future orchestration interface (not built):** a queue that reads open consultation requests, routes each to its responding employee, enforces the reviewer-independence rules from the matrix, and reports status. The record formats in this protocol are the interface that such a tool would read and write.

## 9. Present capability status

This protocol describes how the organization is intended to work. What exists today is the prepared structure and the documented process, not proof that they operate.

| Capability | Status |
|---|---|
| 100 employee definitions | Defined; organization approved by the founder (EO-1) |
| Employee specialization and collaboration responsibilities | Documented |
| Employee discovery | Tested to the extent of the recorded Claude Code checks: a session start reported all 100 definitions |
| Consultation request format | Implemented as documentation and templates |
| Consultation response format | Implemented as documentation and templates |
| Mediated routing through R001 | Documented; real operation not demonstrated |
| Employee-to-employee consultation | Not yet demonstrated end to end |
| Collaborative synthesis | Not yet demonstrated through a real assignment |
| Independent review workflow | Documented; operational execution not demonstrated |
| Automatic consultation queue | Not implemented |
| Automatic routing | Not implemented |
| Autonomous employee collaboration | Not demonstrated |

The only test made is one synthetic record that checks the record format. It is not evidence of operational collaboration. The long-term intention is a network of 100 specialists who consult, challenge, review and collaborate; that is an intention until a real, founder-authorized assignment has been carried through.
