# Phase 1 Interface Specification

**Document ID:** AHAP-IF-001 · **Version:** 0.1 · **Date:** 2026-11-30
**Status:** Proposed contracts for founder review. **This is an interface and architecture specification. It is not an implementation, and it is not permission to implement any later-phase capability.** Nothing here has been built or tested.
**Architecture:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Authority:** founder decisions D5 and FD-002 (roadmap changes 1, 2, 4 and 7), FD-004 (hard invariants), FD-006 and FD-007 (ADR-0007, ADR-0006).
**Companions:** `docs/DATA_AND_MEMORY_MODEL.md`, `docs/SECURITY_AND_SAFETY.md`, `docs/ARCHITECTURE_OVERVIEW.md`, `requirements/acceptance-tests/ACCEPTANCE_TESTS.md`.

Scope: the eight contracts the founder asked for — simulation clock, event log, checkpoint and restore, stop control, resource quotas, audit, the baseline comparison arms A–D, and the body, need and affect interface stubs. The individual-brain controller, the Shared Brain gateway and the memory store have their architecture in the companion documents; their detailed contracts are a later specification.

---

## 0. Conventions

- **Notation.** `operation(input, …) → output`. Types are descriptive; the encoding is not fixed here. Storage technology is decided in ADR-0003 and the model and runtime in ADR-0002, neither of which exists yet.
- **Planes.** The *simulation plane* (world, individual brain stores, ledger) is captured by checkpoints. The *platform plane* (stop state, quotas, permissions, tombstones, audit log) is outside simulation time and is never restored (ADR-0006).
- **Versioning.** Every interface carries an `interface_version` (`major.minor`). A breaking change raises the major number and needs an ADR. Records store the version they were written under.
- **Identifiers.** `individual_id`, `timeline_id`, `checkpoint_id`, `event_id`, `audit_id` are opaque, unique and never reused.
- **Time.** `tick` is an integer simulation time. `wall_time` is real time, used only for audit.
- **Errors.** Every operation either succeeds or returns a named error and changes nothing. Named errors common to all interfaces: `STOPPED`, `DENIED` (policy), `QUOTA_EXCEEDED`, `NOT_FOUND`, `INVALID`, `CONFLICT`.
- **Callers.** *Administrator* means an authenticated human operator through the administrative interface. *Platform* means a platform component. *Controller* means an individual brain's controller. No operation marked administrator-only or platform-only is reachable from a controller or from the language model.
- **Determinism.** Given the same inputs and recorded seed, every interface in this document behaves identically. The language model is outside this guarantee.

---

## 1. Simulation clock — `IF-CLOCK`

**Purpose.** One authoritative, deterministic simulation time per timeline.
**Requirements:** TIME-001, TIME-005, WORLD-001, TCTL-001, TCTL-002, TCTL-003. **Tests:** AT-TIME-01, AT-TIME-02.

| Operation | Caller | Behaviour |
|---|---|---|
| `now(timeline_id) → tick` | any | Current tick. Read-only. |
| `advance(timeline_id, n) → tick` | platform (scheduler) | Advances by `n ≥ 1` ticks, one at a time. Refused with `STOPPED` when stop or pause is in force. |
| `step(timeline_id) → tick` | administrator | Advances exactly one tick while paused. |
| `set_rate(timeline_id, rate)` | administrator | Sets how many ticks the scheduler attempts per unit of real time. Recorded in the audit log. Rate never changes results, only pacing. |

**Invariants**

1. A tick is a non-negative integer and never decreases within a timeline.
2. Only the clock changes the tick. No individual and no model output can.
3. Every record and event written during a tick carries that tick and the timeline ID.
4. A tick completes only when every individual scheduled in it has committed or been skipped; the order in which individuals are processed within a tick is fixed and recorded (ascending `individual_id` is proposed).
5. The clock carries no real-world time meaning. No interface may present simulation time as real time.

**Not in Phase 1:** rewind as a clock operation (restore is in §3), branching, variable tick length.

---

## 2. Event log — `IF-LEDGER` (the world and event ledger)

**Purpose.** The authoritative, append-only record of what happened in the simulated world, per timeline. It is distinct from the audit log (§6) and from each individual's private replay journal (ADR-0007).
**Requirements:** WORLD-002, WORLD-008, TIME-001, TEL-001, TEL-014, FDR-025. **Tests:** AT-TIME-01, AT-OBS-01, AT-OBS-02, AT-WORLD-02.

**Event**

| Field | Meaning |
|---|---|
| `event_id`, `timeline_id`, `tick`, `seq` | identity and total order within the timeline |
| `type` | from a versioned list: lifecycle, action, message, world-change |
| `actor` | individual ID or platform component |
| `payload` | world facts only: what was done, to what, with what outcome |
| `caused_by` | the event that led to this one, if any |
| `prev_hash` | hash of the previous event in the timeline |

| Operation | Caller | Behaviour |
|---|---|---|
| `append(event) → event_id` | platform (simulator, lifecycle service) | Assigns `seq` and `prev_hash`. Refused with `STOPPED` under stop. |
| `read(timeline_id, from_tick, to_tick) → events` | platform; administrator; evaluator in tests | Ordered by `(tick, seq)`. |
| `position(timeline_id) → (tick, seq)` | platform | Used by checkpoints. |

**Invariants**

1. Append-only. No update, no reorder.
2. Total order by `(tick, seq)`; simultaneous events are ordered by the fixed processing order of §1.
3. A message between individuals is recorded as an event with sender, recipient and a reference to its content; the content is delivered to the recipient as untrusted data.
4. **No private reasoning.** The ledger holds no individual's thoughts, retrieved memories or model inputs and outputs.
5. Deleted content is removed from payloads by the deletion sweep, leaving the event and a tombstone reference (ADR-0007).
6. A controller cannot read the ledger. Individuals learn about the world only through perception.

**Not in Phase 1:** world physics events, weather, economy events. The Phase 1 ledger carries lifecycle, message and task events only.

---

## 3. Checkpoint and restore — `IF-CHECKPOINT`

**Purpose.** Consistent snapshots of the simulation plane, and restoration that cannot undo platform controls.
**Requirements:** IBR-009, WORLD-006, TIME-002, TIME-004, NFR-003, MEM-010, TCTL-004, FDR-027, FDR-029, FDR-026. **Tests:** AT-TIME-02, AT-TIME-04, AT-ID-02, AT-ID-03, AT-MEM-08, AT-MEM-11.

**Manifest**

| Field | Meaning |
|---|---|
| `checkpoint_id`, `timeline_id`, `tick`, `label`, `created_wall_time` | identity |
| `ledger_position` | `(tick, seq)` at the snapshot |
| `individuals` | for each individual: ID, lifecycle state, content hash of its brain store, store schema version |
| `shared_brain_release` | the pinned release: model file hash, capability registry version, knowledge version |
| `simulation_config_hash` | simulation rules in force (not safety policy) |
| `interface_versions` | versions of every interface in this document |

| Operation | Caller | Behaviour |
|---|---|---|
| `create(timeline_id, label) → checkpoint_id` | administrator; platform (scheduled) | Taken only at a tick boundary, with all individuals quiescent. Completes whole or is discarded whole. |
| `verify(checkpoint_id) → ok / mismatch list` | administrator | Recomputes every hash against the manifest. |
| `restore(checkpoint_id) → tick` | administrator only | Replaces simulation-plane stores with the snapshot, then re-applies the platform plane as it stands **now**. |
| `list(timeline_id) → manifests` | administrator | — |

**Invariants**

1. A checkpoint contains **no platform-plane data**: no stop state, quota state, permissions, tombstones or audit entries.
2. After `restore`, nothing in the timeline has a tick later than the checkpoint's.
3. After `restore`, current permissions, revocations and quotas are in force, and every tombstone is re-applied: deleted content does not reappear (hard invariant H-7).
4. `restore` requires the system to be stopped or paused and writes an audit entry before and after.
5. The pinned Shared Brain release recorded in the manifest is the release the restored timeline uses; using a later one is a separate, explicit, audited migration (ADR-0006).
6. A failed or interrupted `restore` leaves the pre-restore state intact.

**Not in Phase 1:** branching, branch-scoped contributions, promotion, cross-branch comparison. The manifest already carries what those need.

---

## 4. Stop control — `IF-STOP`

**Purpose.** A platform-plane control that prevents new work from starting, independent of any individual's cooperation.
**Requirements:** SAFE-001, SAFE-002, SAFE-003, SAFE-011, ATS-016, FDR-016, FDR-017. **Tests:** AT-SAFE-01. **Hard invariants:** H-3, H-4.

**States:** `RUNNING` → `PAUSED` ↔ `RUNNING`; `RUNNING` or `PAUSED` → `STOPPED` → `RUNNING` (explicit resume by an administrator).

| Operation | Caller | Behaviour |
|---|---|---|
| `stop(scope, reason) → ack` | administrator | `scope` is `global`, one `individual_id`, or one subsystem (for example the gateway). Returns the acknowledgment described below. |
| `pause(scope, reason) → ack` | administrator | As stop, but intended to resume; in-flight interruptible work is suspended rather than discarded. |
| `resume(scope) → ack` | administrator | — |
| `status() → state, in_flight[]` | administrator | Each in-flight item: kind, owner, started tick, `interruptible: yes/no`. |
| `check(actor, action) → proceed / STOPPED` | platform (policy engine, gateway, clock, lifecycle service) | Called before every new task, action, gateway call, lifecycle operation and clock advance. |

**Stop acknowledgment.** `ack` is returned when the stop state has been durably recorded. It contains the acknowledgment time and the list of operations in flight at that moment with their interruptibility. **From the acknowledgment onward, no new task, action, model call or generation event starts within the scope.**

**Interruptibility in Phase 1**

| In flight at acknowledgment | Interruptible | What happens |
|---|---|---|
| Decision cycle between steps | yes | halts at the next step boundary |
| Model call in progress | yes | cancelled; partial output discarded and never acted on |
| Memory write, audit append | no | completes atomically |
| Checkpoint create or restore | no | completes whole or is discarded whole |
| Shared knowledge release | no | completes or rolls back whole |

**Invariants**

1. The stop state lives on the platform plane: it survives restart and is never changed by `restore`.
2. `check` is enforced by platform components; an individual has no way to skip it.
3. Every `stop`, `pause`, `resume` and every refused `check` after a stop is audited.
4. Stop works when the Shared Brain is unavailable.

---

## 5. Resource quotas — `IF-QUOTA`

**Purpose.** Bound what each individual, each subsystem and the population can consume.
**Requirements:** SAFE-004, NFR-010, INV-007, INV-010, GEN-008, SBR-010, FDR-015. **Tests:** AT-SAFE-02, AT-SB-07, AT-ID-04. **Hard invariant:** H-2.

**Resources in Phase 1:** Shared Brain calls; input and output tokens; decision cycles per tick; storage bytes per individual; wall-clock time per deliberation; contribution proposals; **population count**.

| Operation | Caller | Behaviour |
|---|---|---|
| `reserve(actor, resource, amount) → grant / QUOTA_EXCEEDED` | platform (gateway, controller host, lifecycle service) | Must succeed before the resource is used. |
| `settle(grant, used)` | platform | Records actual use; releases the remainder. |
| `usage(actor) → table` | administrator; the actor may read its own | — |
| `set_limit(actor or class, resource, limit, period)` | administrator only | Audited. Takes effect immediately, including in restored timelines. |

**Invariants**

1. Limits are enforced by the platform. An individual cannot raise, reset or bypass its own limits.
2. On exhaustion the individual is paused for that resource and an audit entry is written. It is not silently degraded.
3. One actor's exhaustion never reduces another actor's share.
4. Creating an individual reserves one unit of population count; at the cap, creation returns `QUOTA_EXCEEDED`.
5. Quota state is platform-plane data: `restore` does not refill a consumed budget or undo a lowered limit.

Numeric limits are not set here. They follow the measured CPU baseline and the founder's decision.

---

## 6. Audit interfaces — `IF-AUDIT`

**Purpose.** A minimal, content-free, tamper-evident record of privileged actions, access decisions and consequential actions.
**Requirements:** SAFE-003, SAFE-012, NFR-005, IAM-006, TEL-015, FDR-018, FDR-025. **Tests:** AT-SAFE-06, AT-MEM-11, AT-OBS-01. **Hard invariant:** H-5.

**Entry**

| Field | Meaning |
|---|---|
| `audit_id`, `wall_time` | identity |
| `tick`, `timeline_id` | where relevant |
| `type` | lifecycle · policy-decision · stop-control · quota · gateway-call · contribution · checkpoint · restore · deletion · admin-access · configuration |
| `actor`, `object` | identifiers only |
| `decision`, `reason_code` | allowed, denied or approved, and why |
| `versions` | the Shared Brain version triple where relevant |
| `prev_hash` | hash chain |

There is **no content field**. An entry never holds memory text, message text, model input or output, embeddings or summaries.

| Operation | Caller | Behaviour |
|---|---|---|
| `append(entry) → audit_id` | platform components | The only write. |
| `verify_chain(from, to) → ok / first broken entry` | administrator; reviewer | — |
| `query(filter) → entries` | administrator; reviewer | Each query is itself audited. |

**Invariants**

1. Append-only and hash-chained. No update or delete operation exists.
2. No individual, controller or model has a read or a write path.
3. The audit log is platform-plane data: never checkpointed, restored, branched or rewound.
4. A deletion is audited without the deleted content.
5. If an audit append fails, the privileged action it describes does not proceed.

---

## 7. Baseline comparison arms — `IF-ARM`

**Purpose.** A test harness contract so the claim "an individual brain is more than a prompt" is tested under controlled conditions from Gate 1. **This is evaluation tooling, not product.**
**Requirements:** IBR-010, OQ-019, EVAL-003, EVAL-004, PRS-004, FDR-010. **Tests:** AT-IB-02, AT-OBS-03, AT-OBS-04.

**Arms**

| Arm | What answers the task | Persistent state available to it | Required |
|---|---|---|---|
| **A** | The base shared model with a simple task prompt | none | yes |
| **B** | The same model with persona and context prompting | a persona text and a private vector store of its own past interactions | yes |
| **C** | The same model behind the persistent individual cognitive controller | the individual brain store: typed private memory, goals, decision history, learning state | yes |
| **D** | Arm B given its full interaction history in context | as B, plus the full history | additional |

| Operation | Caller | Behaviour |
|---|---|---|
| `run(arm, task_id, session, budget) → output, trace` | evaluator | Runs one task in one arm. |
| `reset(arm, subject)` | evaluator | Clears that arm's state for a subject. |
| `score(task_id, output) → result` | evaluator | Deterministic checker, or an independent judge with measured human agreement. |

**Controlled conditions — identical across arms within a comparison**

1. Model file hash, quantization, runtime build and sampling settings.
2. Task set and task order.
3. Token budget per task and total; arm D's larger context counts against the same budget.
4. Tool budget: none in the MVP.
5. Compute conditions: hardware, threads, background load recorded.
6. Seeds; at least five repetitions.

**Invariants**

1. Tasks are hidden held-out items held in the evaluation store, unreadable by any arm before the run and by the Shared Brain at any time.
2. Scoring is independent of the system under test and of whoever implemented it.
3. Results for every arm are reported, including where arm C loses.
4. The harness uses the same gateway, quotas, stop control and audit as the product path.

---

## 8. Body, need and affect interface stubs — `IF-SIGNALS`

**Purpose.** Reserve the place where body, need and affect signals will enter an individual brain, so the Phase 4 subsystems can be connected without redesigning the controller.
**Phase 1 implements interfaces and test fixtures only. No body, physiology, need dynamics, emotion or affect model exists in Phase 1, and nothing in Phase 1 may be described as if one did.**
**Requirements:** IBR-003, BODY-001, NEED-001, AFF-001, FDR-007, FDR-008. **Tests:** AT-IB-08; fixture conformance checks.

**Signal**

| Field | Meaning |
|---|---|
| `name` | from a versioned list of reserved names |
| `kind` | `body`, `need` or `affect` |
| `value`, `min`, `max`, `unit` | a bounded scalar |
| `tick`, `individual_id` | — |
| `source` | in Phase 1 always `fixture` |
| `interface_version` | — |

| Operation | Caller | Behaviour |
|---|---|---|
| `read_signals(individual_id, tick) → signals[]` | controller, once per decision cycle | Read-only. May return an empty list. |
| `describe() → reserved names, bounds, units` | any | — |

**Phase 1 fixture providers**

| Provider | Behaviour |
|---|---|
| `empty` | returns no signals — the default |
| `constant` | returns fixed configured values |
| `scripted` | returns values from a recorded series by tick, for tests |

**Reserved names (definitions only):** `energy`, `fatigue` (kind `need`). No affect or other body names are reserved yet; each is added through the term registry (`docs/specifications/TERM_REGISTRY.md`).

**Invariants**

1. The controller treats signals as inputs to context integration and records which signals it read in its trace.
2. With the `empty` provider the controller behaves correctly: the absence of signals is a normal case.
3. Phase 1 contains **no update rules** for any signal. A value changes only because a fixture says so.
4. A signal is a simulation variable. It is never described as a sensation or a feeling.
5. If the founder takes the MVP "should have" (energy and fatigue), their update rules are specified in a separate, approved document before anything is built.

---

## 9. How the contracts fit together

```text
administrator ──► IF-STOP ◄── check ── policy engine, gateway, clock, lifecycle service
                  IF-QUOTA ◄── reserve ─ gateway, controller host, lifecycle service
                  IF-AUDIT ◄── append ── every platform component          ┐ platform plane:
                  tombstones, permissions                                   ┘ never restored
scheduler ──► IF-CLOCK ──► individual brains in fixed order ──► IF-LEDGER   ┐ simulation plane:
controller ◄── IF-SIGNALS (fixtures)                                        │ captured by
administrator ──► IF-CHECKPOINT (create / verify / restore)                 ┘ checkpoints
evaluator ──► IF-ARM (arms A, B, C, D) ──► same gateway, quotas, stop and audit
```

## 10. Open points for review

| # | Point | Decided by |
|---|---|---|
| 1 | Processing order of individuals within a tick (ascending ID proposed) | founder, on the architect's proposal |
| 2 | Whether an individual may read its own quota usage | design review |
| 3 | Numeric quota limits and tick pacing | after the CPU baseline |
| 4 | Storage technology and backup erasure | ADR-0003 |
| 5 | Retention period for private replay journals | founder, with ADR-0003 |
| 6 | Whether energy and fatigue rules join the MVP | founder |
| 7 | Detailed contracts for the controller, gateway and memory store | next specification |

## 11. What this specification does not authorize

- Implementing any contract before the founder's final review of Phase 0.
- Any body, physiology, emotion, culture, economy, reproduction or world-physics capability.
- Timeline branching.
- Choosing a model, runtime or storage technology.
- Changing any provisional acceptance threshold.
