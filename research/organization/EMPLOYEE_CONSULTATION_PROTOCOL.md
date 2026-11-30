# Employee Consultation Protocol

**Document ID:** AHAP-ORG-CONSULT · **Date:** 2026-11-30
**Architecture this organization serves:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Status of research:** no research assignment has been authorized. This document describes a prepared structure and a documented process; it records no finding and demonstrates no operation. EMPLOYEE ORGANIZATION STATUS: APPROVED BY THE FOUNDER (2026-11-30, decision EO-1).

The formal mechanism by which one employee asks another a question.


**Capability status.** This is a documented process. It has not been exercised on a real assignment; see `research/organization/EMPLOYEE_COLLABORATION_PROTOCOL.md` §9.

## 1. When to consult

Consult when a question is outside your specialization, when your interpretation depends on another field, when a claim needs verification you are not the right person to give, or when you disagree with a colleague's finding. Do not consult for what you can answer within your expertise, or to collect agreement.

## 2. The consultation record

One file per consultation, in `research/assignments/<assignment-id>/collaboration/`, named by its collaboration ID. Every record has these fields:

| # | Field | Filled by | Notes |
|---|---|---|---|
| 1 | Collaboration ID | requester | `COL-<assignment number>-<sequence>`, never reused |
| 2 | Requesting employee ID | requester | R-number |
| 3 | Responding employee ID | requester | R-number, or a named human role such as `HUMAN-CULTURAL-REVIEWER` |
| 4 | Research assignment ID | requester | `RA-<number>` |
| 5 | Question | requester | One bounded question |
| 6 | Reason for consultation | requester | Why this needs another specialist |
| 7 | Required expertise | requester | The specialization required |
| 8 | Supporting evidence | requester | Source-record IDs or documents, if any |
| 9 | Expected response format | requester | For example: yes/no with evidence; a short analysis; a list of sources |
| 10 | Priority | requester | low, normal or high, with the reason |
| 11 | Response | responder | The answer, or a statement that it cannot be answered |
| 12 | Sources | responder | Source-record IDs with verification level |
| 13 | Limitations | responder | What the responder did not check or cannot judge |
| 14 | Disagreement or uncertainty | responder | Where the responder is unsure or disagrees with the requester |
| 15 | Status | orchestrator and both | OPEN · ANSWERED · FOLLOW-UP · UNANSWERED · DISPUTED · ESCALATED · CLOSED |
| 16 | Resolution | orchestrator and both | What was done with the answer: accepted, rejected with reason, or left open |
| 17 | Related research documents | orchestrator and both | Notes, syntheses or other consultations this relates to |

Templates: `research/organization/COLLABORATION_REQUEST_TEMPLATE.md` for fields 1–10 and `research/organization/COLLABORATION_RESPONSE_TEMPLATE.md` for fields 11–17.

## 3. Lifecycle

```text
requester writes the request (OPEN)
        │
orchestrator routes it to the responding employee
        │
responder answers ──► ANSWERED        responder cannot answer ──► UNANSWERED ──► re-route or ESCALATED
        │
requester accepts ──► CLOSED          requester needs more ──► FOLLOW-UP (new record, linked)
        │
requester disagrees ──► DISPUTED ──► a third independent specialist is consulted
                                     (research/organization/RESEARCH_DISAGREEMENT_PROTOCOL.md)
```

## 4. Rules

1. **One question per record.** A follow-up is a new record that links to the first.
2. **Several responders** may answer the same question; each writes its own response section, and they are not merged into one voice.
3. **An unanswered question stays on the record** as UNANSWERED. It is not deleted and not answered by guesswork.
4. **A responder outside its expertise says so** and names who should be asked instead.
5. **Human responders.** Where a human specialist is required — a qualified cultural reviewer, a fluent Tamil reviewer, a lawyer, the independent reviewer — the responding ID is that human role, the request is passed to the founder to arrange, and the status is ESCALATED until a human has answered. No employee answers in a human reviewer's place.
6. **Sources in a response** follow the research integrity rules: a source record and a verification level for each.
7. **No private reasoning** is recorded: the question, the evidence, the answer, the limits and the outcome are.
8. **Protected material** — secrets, held-out evaluation items, private memories of simulated individuals — is never placed in a consultation.

## 5. Examples of future consultations

These illustrate routing. None has taken place.

| Requester | Responder | Kind of question |
|---|---|---|
| R012 Neuroscience | R014 Memory Systems | Is this interpretation of a memory finding sound? |
| R028 Genetics and Inheritance | R089 Cognitive Architectures | Is this computational inheritance mechanism technically feasible? |
| R011 Cognitive Science | R034 Human Development | Does this developmental assumption hold? |
| R057 History | R058 Archaeology | Does the material evidence support this historical claim? |
| R060 Tamil Language and Culture | HUMAN-CULTURAL-REVIEWER | Is this culturally sensitive conclusion acceptable? |
| R088 Computer Science | R004 Methodology Auditor | Is this experimental design sound? |
| R002 Research Librarian | R003 Source Verifier | Is the provenance of this source confirmed? |
| R096 Software Architecture | R097 Security and Privacy | Does this design hold its isolation guarantees? |
| any two in dispute | a third independent specialist | Which position does the evidence support? |
| R009 Evidence Synthesis Editor | several domain specialists | What does each domain's verified evidence say? |
