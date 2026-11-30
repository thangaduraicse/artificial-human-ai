# ADR-0007 — Forgetting, memory distortion, deletion and audit retention

**ADR ID:** ADR-0007
**Status:** Approved by the founder on 2026-11-30 (decision FD-006 in `docs/decisions/DECISION_LOG.md`). The storage mechanisms in "Implementation approach" are proposals that implement the decision.
**Architecture:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.

## Context

Memory must be fallible and deletable (MEM-003, MEM-008, MEM-009, DATA-007) while state changes must be auditable and replayable (INV-005, NFR-005, WORLD-008). Issue C-05 in `docs/reviews/PHASE0_ARCHITECT_REVIEW.md`.

## Requirements affected

MEM-003, MEM-007, MEM-008, MEM-009, MEM-012, DATA-006, DATA-007, INV-005, NFR-004, NFR-005, SAFE-003, SAFE-012, TIME-002, TIME-004, WORLD-008, TEL-001 … TEL-016.

## Decision

### 1. MVP: forgetting only

The MVP implements forgetting and retrieval degradation. It does **not** simulate false memories or intentionally distort an individual's autobiographical memory.

### 2. Memory distortion: later, optional research

If ever implemented, as an explicitly labelled research capability, it must:

- distinguish the authoritative event record from the individual's current recollection;
- retain provenance for the source event and for each reconstruction;
- represent uncertainty and confidence;
- never silently rewrite the authoritative world or event ledger;
- make reconstructed or distorted recollections inspectable by authorized evaluators;
- never be used to manipulate real users.

### 3. Definitions

| Term | Definition |
|---|---|
| **Forgetting** | A cognitive, retrieval-level process in which an item becomes less accessible or is no longer recalled. It does not, by itself, erase the stored record. |
| **Deletion** | An authorized data-erasure operation that removes the specified content from active primary storage and from derived stores within the declared deletion scope. |
| **Audit retention** | Retention of minimal non-content metadata recording that a deletion occurred. The audit record must not preserve the deleted memory's text, media, embedding, summary or sensitive contents. |

### 4. Deletion scope

A deletion must state its treatment of each of these, and the test checks each:

| Location | Treatment |
|---|---|
| Primary storage (the individual brain store) | content erased; a content-free tombstone remains |
| Search and vector indexes | entries removed |
| Caches, including runtime context and saved slot state | purged |
| Summaries and consolidated records derived from the item | re-derived without it, or removed if they cannot stand without it |
| The individual's private replay journal | the item's content erased; replay from before that point is then no longer exact, and this is recorded |
| Checkpoints and replicas on the platform | swept: content erased in every retained checkpoint of every branch |
| Backups | removed at the next backup rotation, within a stated retention limit; until then the backup is flagged so that a restore re-applies the tombstone |
| Exports already handed outside the platform | **cannot be reached**; this is disclosed at export time and at deletion time |

Deletion markers apply across all timeline branches. A rewind or branch cannot resurrect deleted content, because tombstones live on the platform plane and are re-applied on every restore (ADR-0006).

If a legal or operational retention exception ever applies, it must be disclosed and narrowly scoped. None is defined at present.

### 5. Audit is minimal and content-free

The audit system records the minimum necessary event metadata, access decisions and consequential actions. It does **not** log raw private thoughts or full private memories to appear complete.

## Implementation approach (proposed)

Three records that were one "event log" in the first draft of the data specification are separated:

| Record | Holds | Content? | Who reads | Deletable |
|---|---|---|---|---|
| **Audit log** (platform plane) | who did what to which object, when, with what decision: lifecycle operations, policy decisions and denials, stop and override actions, gateway calls by capability and version, contribution reviews, deletions | **no private content** — identifiers, types, hashes, decisions | administrator, reviewer | no; append-only, hash-chained |
| **World and event ledger** (simulation plane) | authoritative record of events in the simulated world: actions taken, messages exchanged as events, world changes | world facts only; never an individual's internal reasoning | simulator; administrator | within deletion scope |
| **Private replay journal** (per individual, part of its private data) | the individual's decision trace and recorded model outputs, which exact replay needs | **yes, private** | that individual's controller; authorized evaluators | yes — within deletion scope like any private record |

Consequences of this separation, stated plainly:

- Exact replay depends on the private replay journal. Where its content has been deleted, replay across that point is statistical, not exact.
- Whether backups use cryptographic erasure (a key per individual, destroyed on deletion) is an implementation choice for ADR-0003. Without it, deleted content persists in backups until rotation, and the retention limit must say so.

## Options considered

(a) A single complete event log containing all content — rejected: it defeats deletion and logs private thought. (b) No content journal at all — rejected for the MVP: exact replay and several acceptance tests need recorded model outputs. (c) The three-way separation above.

## Test plan

AT-MEM-06 (forgetting matches the documented rule; forgotten records still exist), AT-MEM-11 (deletion sweep of every location in §4; audit record is content-free), AT-TIME-04 (restore and branch cannot resurrect deleted content), AT-SAFE-06 (audit completeness and tamper evidence), AT-OBS-02 (replay exactness and its stated limits).

## Revisit trigger

A decision to research memory distortion; the choice of backup mechanism; any proposed retention exception.
