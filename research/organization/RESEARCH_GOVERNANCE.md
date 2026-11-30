# Research Governance

**Document ID:** AHAP-ORG-GOV · **Date:** 2026-11-30
**Architecture this organization serves:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Status of research:** no research assignment has been authorized. This document describes a prepared structure and a documented process; it records no finding and demonstrates no operation. EMPLOYEE ORGANIZATION STATUS: APPROVED BY THE FOUNDER (2026-11-30, decision EO-1).


**Capability status.** This is a documented process. It has not been exercised on a real assignment; see `research/organization/EMPLOYEE_COLLABORATION_PROTOCOL.md` §9.

## 1. The research lifecycle

```text
research question
   → research assignment            (founder authorizes)
   → specialist assignment          (orchestrator)
   → cross-domain consultation
   → literature discovery
   → source verification            (not by the author)
   → evidence records
   → independent analysis
   → collaborative synthesis
   → independent review             (not by an author or collaborator)
   → disagreement resolution, or documentation
   → founder approval
   → approved knowledge publication
```

## 2. Kinds of statement

Every statement in a research output is labelled as one of these, and they are never blended:

| Kind | Meaning | Typical source |
|---|---|---|
| Scientific evidence | A finding from empirical research, with its strength and limits | peer-reviewed studies, reviews |
| Historical fact | An event or condition supported by historical sources | primary documents, scholarship |
| Cultural account | A description of a practice by people who hold it or study it | named human sources, ethnography |
| Oral tradition | Knowledge transmitted by word of mouth | recorded, attributed accounts |
| Belief | What a person or tradition holds to be true | the tradition's own sources |
| Mythology | Traditional narrative | recorded variants with provenance |
| Fiction | Invented narrative | the work itself |
| Computational hypothesis | A proposed mechanism for the platform, not yet tested | the project's own reasoning |
| Experimental observation | What the project measured, with its conditions | the project's raw results |
| Founder decision | What the founder has decided | the decision log |

A cultural account, a belief or a myth is recorded as what it is. It is not converted into scientific evidence, and scientific method is not used to rank traditions.

## 3. Roles and separation

Author, collaborator, source verifier, methodology auditor, independent reviewer and founder are different roles held by different parties for any one piece of work. See `research/organization/EMPLOYEE_COLLABORATION_PROTOCOL.md` §4.

## 4. From research to product

Research findings never become product requirements or Shared Brain knowledge automatically. Each stage has an owner and leaves a traceable artefact.

| # | Stage | Artefact | Who may produce it | Gate to the next stage |
|---|---|---|---|---|
| 1 | Research evidence | verified evidence, synthesis | research employees | source verification and independent review |
| 2 | Computational hypothesis | hypothesis record with a disconfirmation condition | research employees | methodology audit |
| 3 | Architecture proposal | proposal with at least two alternatives | architect, with research input | founder agrees to consider it |
| 4 | Requirements | change proposal with new requirement IDs | architect | **founder approval**; master document versioned |
| 5 | Architecture Decision Record | ADR | architect | **founder approval** |
| 6 | Acceptance tests | tests in the acceptance-test document | architect, evaluation specialists | founder approval of thresholds |
| 7 | Approved implementation task | task citing requirement IDs and ADR | architect | **founder approval** of the phase |
| 8 | Engineering | code and tests | implementer | tests run |
| 9 | Independent validation | evidence pack reviewed | evaluator and independent human reviewer, not the implementer | reviewer's written finding |
| 10 | Founder approval | gate decision in the decision log | founder | — |

Traceability: every artefact cites the artefact before it — requirement to evidence, ADR to requirement, test to requirement, task to ADR and test, evidence pack to test.

Research employees do not change the approved architecture, the master requirements, an ADR or an acceptance test. They produce stages 1 and 2 and contribute to 3.

## 5. Publication to the Shared Brain

Nothing a research employee writes is Shared Brain knowledge. Approved knowledge enters the product's shared knowledge only through the contribution pipeline of `docs/DATA_AND_MEMORY_MODEL.md` §8, after the founder's approval.

## 6. Integrity rules

`.claude/rules/research-integrity.md`, `.claude/rules/security.md` and `.claude/rules/traceability.md` apply to all research. In addition: consensus does not replace evidence; no employee is an authority outside its expertise; no AI employee is a cultural, legal or medical authority; private reasoning is not recorded; negative results are recorded.

## 7. Data, retention and deletion in research

| Matter | Rule |
|---|---|
| Secrets, held-out evaluation items, private memories of simulated individuals | Not readable by research employees; never placed in research records |
| Source licences | Recorded in every source record; copyrighted full texts stay out of the repository |
| Provenance | Every record names its author employee, its assignment and its sources |
| Reproducibility | Experiment records carry versions, seeds and conditions; raw results are never overwritten |
| Retention | Research records are kept in version control |
| Deletion | A record found to contain protected or unlicensed material is removed by an administrator, with a note of the removal that does not repeat the content; history rewriting needs the founder's instruction |
| Audit | The collaboration record and the decision log are the audit trail |
