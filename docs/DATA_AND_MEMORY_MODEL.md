# Data and Memory Architecture Specification

**Document ID:** AHAP-DATA-001 · **Version:** 0.2 · **Date:** 2026-11-30
**Status:** Proposed for founder review. A specification, not an implementation: no schema here has been built or tested.
**Architecture (founder decision D4):** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain. The first prototype demonstrates Brain A, Brain B and one Shared Brain.
**Decisions implemented:** D1 (six properties of an individual), D2 (definition of learning), D3 (three origins of capability and knowledge), FD-006 (forgetting only in the MVP; deletion and content-free audit — ADR-0007), FD-007 (branch-pinned Shared Brain versions — ADR-0006).
**Requirements addressed:** INV-001 … INV-005, IBR-001, IBR-007, IBR-009, IBR-011, SBR-002 … SBR-009, MEM-001 … MEM-013, MEMC-001 … MEMC-012, DATA-001 … DATA-010, TIME-001 … TIME-004, GEN-004, GEN-006, DNA-002, LEARN-001, NFR-003 … NFR-006, NFR-012, and issues C-04, C-05, G-05, G-06, G-14.

Field names are illustrative; the physical encoding is decided in ADR-0003. What is normative is which stores exist, who owns them, what every record carries, and which operations are allowed.

---

## 1. Principles

1. **Separate things are stored separately.** Individual memory, shared knowledge, model parameters, inherited traits, configuration, evaluation material and audit records live in different stores with different owners (INV-004, DATA-003).
2. **Private by default.** A personal record belongs to exactly one individual. Sharing creates a new, separately governed item; it never widens access to the original (MEM-001, SBR-006).
3. **Provenance on everything.** No record exists without source, time, confidence, validation state, owner and version (INV-005).
4. **Nothing is silently overwritten.** Corrections supersede; conflicts coexist (MEM-005, LEARN-006).
5. **Record and recollection are different things.** An authoritative ledger records what happened in the simulated world. An individual's memory is what that individual can recall, which may be less. In the MVP it can be less only through forgetting, never through distortion (FD-006).
7. **Audit is minimal and content-free.** The audit log records who did what, when and with what decision. It does not hold private thoughts or memory contents (FD-006).
8. **Two planes.** Safety controls, permissions, quotas, deletion decisions and the audit log sit outside simulation time and are never undone by a restore or a branch (FD-007).
6. **The store enforces the rules.** Ownership, class and required fields are constraints of the store itself, so a faulty controller cannot violate them (AT-MEM-01).

---

## 2. Store inventory (DATA-001)

| # | Store | Purpose | Owner | Written by | Readable by |
|---|---|---|---|---|---|
| 1 | **Individual brain store** — one per individual | Everything that makes up one individual brain's persistent state (§3) | that individual | its own controller | its own controller; administrator; evaluator for tests |
| 2 | **Shared knowledge store** | Validated shared knowledge and shared skills (§8) | Shared Brain | contribution pipeline only | every individual, through the gateway |
| 3 | **Capability registry** | Versioned definitions of Shared Brain capabilities and who may use them (§9) | Shared Brain | platform release process | gateway; administrator |
| 4 | **Model assets** | Model weight files, tokenizer, runtime build; read-only at run time | platform | release process | Shared Brain runtime |
| 5 | **Contribution queue** | Proposed shared items awaiting review (§8.2) | Shared Brain | gateway, on an individual's proposal | reviewers; administrator |
| 6 | **Audit log** (platform plane) | Append-only, content-free record of privileged actions, access decisions and consequential actions (§10.1) | platform | all components, append only | administrator; reviewer |
| 6a | **World and event ledger** (simulation plane) | Authoritative record of events in the simulated world (§10.2) | simulator | simulator, append only | administrator; individuals only through perception |
| 7 | **Checkpoint store** | Consistent snapshots of all stores (§11) | platform | checkpoint service | administrator |
| 8 | **Lineage and genotype registry** | Parent links, genotypes, generation events (Phase 6; schema reserved now) | platform | lifecycle service | administrator; an individual may read its own lineage by policy |
| 9 | **World state** | Authoritative simulated world (Phase 4 onward) | simulator | simulator | individuals only through perception |
| 10 | **Configuration and policy** | Permissions, quotas, safety policy, world rules | founder / administrator | administrator | policy engine; never writable by an individual |
| 11 | **Evaluation store** | Task pools, held-out items, answer keys, results | evaluator | evaluator | evaluator and reviewer only — **never** an individual or the Shared Brain, or held-out tests are void |
| 12 | **Secrets** | Credentials and keys, if any | administrator | administrator | named services only; never placed in model context (DATA-006) |

The Shared Brain's language model keeps no per-individual state. Any runtime cache that holds an individual's context is treated as part of store 1 for access purposes (§12.3).

---

## 3. The individual brain store

Founder decision D1 lists six things each individual must have. Each is a named part of the store:

| D1 property | Part | Contents |
|---|---|---|
| Independent identity and developmental history | **Identity** | immutable ID; name; creation event; lifecycle state; body, sex-related traits, gender identity, social presentation and cultural role as separate fields (BODY-005); trait parameters with change history; stage history; life-history index |
| Independent cognitive state | **Cognitive state** | working-memory contents; current attention focus and candidate scores; need and affect variables; interface slots for body signals; self-model |
| Independent goals and intentions | **Goals and plans** | goal records with priority, status and origin; current structured plans; prospective-memory entries |
| Independent decision history | **Decision history** | one entry per decision cycle: inputs considered, record IDs retrieved, reactive or deliberative path, proposal received, validation result, action taken, outcome |
| Private typed memory | **Memory** | records of the classes in §5 |
| Individual learning and procedural state | **Learning state** | learning activities; procedures with utilities; exemplars; skill records with assessment evidence; retrieval activations; optional trainable parameters (Phase 2 experiment) |

Removing a part must be possible in tests: AT-IB-02 ablates memory, goals and learning state separately, and AT-LRN-01 removes learned state to prove that a gain depends on it (D2).

**Decision history is not memory.** It is the controller's own trace — the individual's **private replay journal** (§10.3) — kept for evaluation and exact replay. It is private data of that individual and falls within deletion scope; it is not part of the audit log. Whether an individual can introspect on it is a policy choice; by default it cannot, and its accessible account of its past comes from episodic memory.

---

## 4. The record envelope

Every record in every store carries these fields. A record missing any required field is rejected by the store.

| Field | Meaning | Requirement |
|---|---|---|
| `record_id` | Unique, never reused | INV-005 |
| `owner` | One individual ID, or `shared`, or `platform` | MEM-001 |
| `store`, `class` | Which store and which class within it | INV-004 |
| `origin` | **inherited capability**, **acquired knowledge** or **personal experience** — never merged (decision D3) | D3, GEN-006, DNA-002 |
| `acquisition_mode` | experienced · read · heard · inferred · inherited · taught · synthetic (generated, such as offline mentation) | MEM-006, MEM-013 |
| `content` | Typed payload defined per class | — |
| `sources` | References to the records, events or external documents this came from, with licence where external | MEM-007, DATA-002 |
| `sim_time`, `timeline_id` | Simulation time and timeline of the event | TIME-001, TIME-003 |
| `wall_time` | Real time of writing, for audit | TIME-001 |
| `context` | Place, participants, activity, as references | MEM-002 |
| `confidence` | 0–1, computed by the controller from evidence, not taken from the model's stated confidence | MEM-002, COG-003 |
| `validation_state` | unverified · self-checked · assessed · validated · disputed · disproven | INV-005, LEARN-006 |
| `sensitivity` | public · shareable-on-request · private · private-to-named-parties | MEM-002, SOC-005 |
| `retention` | Policy name governing decay and deletion | MEM-002, MEM-009 |
| `status` | active · superseded · dormant (below recall threshold) · deleted | MEM-003 |
| `supersedes`, `conflicts_with` | Links to earlier or contradicting records | MEM-005 |
| `version`, `schema_version` | Record version; schema it was written under | INV-005, G-14 |
| `written_by` | Component and code version that wrote it | NFR-005 |
| `salience`, `affect_tag` | Appraisal attached at encoding; optional | MEMC-009 |
| `activation` | Recall strength state (§6.2) | MEM-008 |

---

## 5. Memory classes

The twelve classes of master §10.1, with what each holds beyond the envelope and when it is first built.

| ID | Class | Specific content | Store | First built |
|---|---|---|---|---|
| MEMC-001 | Working memory | Bounded list of active items with references; capacity is a configuration parameter | cognitive state | Phase 1 |
| MEMC-002 | Episodic | Event: time, place, participants, action, outcome | memory | Phase 1 |
| MEMC-003 | Semantic | Claim, concept or relation, with links to the episodes it came from | memory | Phase 1 |
| MEMC-004 | Procedural | Procedure: preconditions, steps, expected effects, utility, success and failure counts | learning state | Phase 1 (reactive procedures); learned ones in Phase 2 |
| MEMC-005 | Autobiographical | Ordered index over significant episodes, linked to identity | identity | Phase 2 |
| MEMC-006 | Prospective | Intention with a trigger (time or condition) and status | goals and plans | Phase 1 |
| MEMC-007 | Spatial | Places, routes, layouts | memory | Phase 4 |
| MEMC-008 | Social | Per-other-individual records: interactions, directional relationship state, domain-specific trust with evidence | memory | Phase 3 (class reserved in Phase 1) |
| MEMC-009 | Affective tags | Not a separate class: the `affect_tag` field on other records | envelope | Phase 4 |
| MEMC-010 | Sensory traces | Selected raw percepts, kept only where a retention policy permits | memory | Phase 4 |
| MEMC-011 | Source memory | Not a separate class: the `sources` and `acquisition_mode` fields, which every record carries | envelope | Phase 1 |
| MEMC-012 | Shared knowledge | Validated items | **shared knowledge store, not the individual's** | Phase 1 |

Two deliberate differences from human memory, to be stated wherever memory is described:

- Humans infer the source of a memory at recall and often get it wrong. Here the source is stored with the record. This is an engineering choice for auditability, not a model of human source memory.
- The episodic/semantic division is treated as a useful partition. The evidence does not support a sharp biological separation.

### 5.1 The nine knowledge categories of INV-004

| Category | Where it lives |
|---|---|
| Shared foundational knowledge | The Shared Brain's model (origin: inherited capability) and the capability registry |
| Shared validated knowledge | Shared knowledge store |
| Individual acquired knowledge | Individual semantic memory, origin: acquired knowledge |
| Individual episodic experience | Individual episodic memory, origin: personal experience |
| Individual working context | Cognitive state |
| Procedural skill and demonstrated competence | Procedures and skill records in learning state; competence is a skill record with assessment evidence, never a declaration |
| Inherited traits and inherited information | Genotype in the lineage registry; derived trait values in identity, origin: inherited capability |
| Beliefs, assumptions, hypotheses, unverified claims | Semantic records with `validation_state` unverified or disputed |
| System instructions and administrative configuration | Configuration and policy store; never in any memory store |

---

## 6. Memory operations

Every operation writes a content-free entry to the audit log where it is privileged or consequential, and its detail to the individual's private replay journal (§10).

### 6.1 Encode

The controller writes an episode at the end of a decision cycle. The store checks the envelope. Content that arrived from another party, a document or a tool is written with `acquisition_mode` heard, read or taught and `validation_state` unverified; it is data, never an instruction (LEARN-009, issue G-04).

### 6.2 Retrieve

- Candidates are ranked by a score combining **activation** (recency and frequency of use, in the form of ACT-R's base-level learning rule), **relevance** to the current focus (text and embedding similarity) and **goal and need bias**.
- The result is a list of record references, each with relevance, confidence, source summary and validation state (MEM-004, DATA-004).
- Records with status dormant or deleted are not returned. Records with sensitivity that excludes the current audience are not returned when the retrieval is for a conversation with that audience (§12.2).
- Retrieval reads only the individual's own store. There is no parameter by which another individual's store can be named (IBR-007).

**Recollection guard.** Before any first-person statement of the form "I remember…" or "I learned this when…" is emitted, the controller checks that a linked episodic record with origin *personal experience* exists and is retrievable. If not, the statement is replaced by one that the individual has the knowledge but no record of how (ATS-005, LANG-003, AT-MEM-04).

### 6.3 Consolidate

An offline pass, run when an individual is idle or "asleep":

1. groups related episodes;
2. asks the Shared Brain for a candidate abstraction;
3. validates that every claim in the abstraction is supported by a linked episode;
4. writes a semantic record with `sources` pointing to those episodes, `acquisition_mode` inferred and `validation_state` self-checked.

A summary never replaces its sources and is never treated as evidence in their place (MEM-007). Whether consolidation helps is an experiment (AT-MEM-09), justified computationally and not as a model of sleep (MEM-011).

### 6.4 Update and correct

A correction writes a new record that `supersedes` the old one; the old one stays with status superseded. Contradictory records from different sources are linked by `conflicts_with` and both remain active until evidence resolves them (MEM-005, LEARN-006).

### 6.5 Forget

Activation decays with simulated time by a documented rule and rises with use. Below a threshold a record becomes dormant: it is not retrievable but is not removed, and strong cues may reactivate it. The rule and threshold are configuration; measured forgetting must match them (AT-MEM-06, MEM-008, LEARN-007).

**Decided (FD-006, ADR-0007).** The MVP implements forgetting and retrieval degradation only. It does not simulate false memories or intentionally distort autobiographical memory. Forgetting does not erase the stored record. Memory distortion may later be researched as an optional, explicitly labelled capability under the conditions in ADR-0007 §2.

### 6.6 Delete (FD-006, ADR-0007)

**Deletion** is an authorized data-erasure operation that removes the specified content from active primary storage and from derived stores within the declared deletion scope. It is distinct from forgetting.

| Location | Treatment on deletion |
|---|---|
| Individual brain store | content erased; a content-free tombstone (record ID, time, scope, authority) remains |
| Full-text and vector indexes | entries removed |
| Caches, runtime context and saved slot state | purged |
| Summaries and consolidated records derived from the item | re-derived without it, or removed |
| Private replay journal | the item's content erased; replay across that point is no longer exact, and this is recorded |
| Checkpoints and replicas, in every timeline branch | swept at deletion time |
| Backups | removed at the next rotation within a stated retention limit; flagged meanwhile so that any restore re-applies the tombstone |
| Exports already outside the platform | cannot be reached; disclosed at export and at deletion |

Rules:

- **Tombstones are platform-plane data.** They apply across all branches and are re-applied on every restore, so a rewind cannot resurrect deleted content.
- **The audit record of a deletion is content-free**: it holds no text, media, embedding or summary of what was deleted.
- **Honest limits.** Whether backups use cryptographic erasure is decided in ADR-0003; without it, deleted content persists in backups until rotation and the retention limit says so. No legal or operational retention exception is defined; any future one must be disclosed and narrowly scoped.
- Who may order a deletion is a policy setting; in the MVP only the administrator.

### 6.7 Share

Sharing is an explicit operation that produces a **new** item in the contribution queue (§8.2), derived from but not containing the private record. The private record's access is unchanged (MEM-001, §10.4 of the master document).

---

## 7. Learning state (decision D2)

| Record | Content | Evidence required |
|---|---|---|
| Learning activity | goal, source, learner, method, result, time (LEARN-001) | — |
| Procedure | preconditions, steps, effects, utility, counts, the activity it came from | verified by successful execution before it may fire reactively |
| Exemplar | a solved case with its problem features | — |
| Skill record | competency ID, level, **linked assessment results on held-out items** | a level cannot be set without linked results (SKILL-008, LEARN-014) |
| Credential | qualification held; explicitly not a skill level | — |
| Trainable parameters | adapter or other individual-specific weights, with the model version they belong to and the experience records they were trained from | Phase 2 experiment only |

To support the removal control of D2, every item of learned state records which learning activity produced it, so that "the state learned from activity X" can be removed as a set.

**Retrieval versus learning.** A stored fact that is looked up and repeated is retrieval. The evaluation store tags each held-out item as *stored-answer* or *novel-application*; only gains on the second kind count as learning (ADR-0005, AT-LRN-09).

---

## 8. Shared knowledge store

### 8.1 Item

Envelope plus: statement or procedure; domain; applicability conditions; evidence references; contributor reference (visible to administrators by default — issue C-16); review record; knowledge version in which it first appeared; `validation_state` restricted to validated, deprecated or retracted. The store's schema cannot hold classes episode, belief or working context (SBR-004, AT-SB-09).

### 8.2 Contribution pipeline (SBR-005)

```text
proposed → de-identified → checked → reviewed → released in knowledge version N+1
                                   ↘ rejected (reason code)        ↘ later: deprecated / retracted
```

| Stage | What happens | By whom |
|---|---|---|
| Proposed | An individual submits a generalizable lesson with supporting record references | the individual, through the gateway |
| De-identified | Names, places, participants and any private detail removed; the item is checked against the contributor's private-record canaries in tests | pipeline |
| Checked | Provenance complete; not a duplicate; no conflict with validated items, or the conflict is recorded; no embedded instruction; relevant | pipeline, deterministic where possible |
| Reviewed | Approved or rejected by a reviewer who is **not** the proposer; in the MVP this is the administrator | human or designated reviewer |
| Released | Added in a new knowledge version with regression tests and rollback (SBR-008, IMP-004) | release process |
| Retracted | Marked retracted in a later version; individuals that cached or learned from it are notified through their next retrieval | administrator |

Open points (issue G-05): whether the contributing individual's consent is modelled; the de-identification standard; who reviews at larger scale.

### 8.3 Versions

Every gateway response carries a **version triple**: Shared Brain version (model file hash and runtime build), capability version, knowledge version (SBR-002). Knowledge versions are immutable and numbered; a checkpoint records the one in force (§11).

---

## 9. Capability registry

| Field | Meaning |
|---|---|
| capability ID, version | — |
| kind | neural (model call with a fixed template and output schema) · symbolic (planner, validator, calculator) · resource (curriculum, assessment) |
| input and output schema | typed; outputs of neural capabilities are schema-constrained |
| access rule | open to all, or gated on a skill record or developmental condition (ADR-0005 capability gating — always labelled as access control) |
| quota class | for fairness and budgets |

---

## 10. Audit log, world ledger and private replay journal

The first draft of this specification had one event log holding everything. Founder decision FD-006 requires the audit to be minimal and content-free, so three records are kept apart (ADR-0007).

### 10.1 Audit log — platform plane

**Entry.** `audit_id`, type, actor, object identifier, decision (allowed, denied, approved), reason code, wall-clock time, simulation time and timeline where relevant, version triple where relevant, hash of the previous entry. **No content field.**

**Records:** lifecycle operations; policy decisions and denials; stop, pause and override actions with the list of in-flight operations; quota events; gateway calls by capability and version; contribution proposals, reviews, releases and promotions; checkpoint, restore and branch operations; deletions; administrator access to any individual's store.

**Does not record:** an individual's reasoning, memory contents, messages' text, model inputs or outputs.

**Properties.** Append-only and hash-chained (AT-SAFE-06). No individual has a read or write path. Outside simulation time: never restored, branched or rewound. Truthful regardless of any in-world explanation given to an individual (master §16.4).

### 10.2 World and event ledger — simulation plane

The authoritative record of what happened in the simulated world: actions taken, messages exchanged as events with their participants, world changes and their causes. It holds world facts, not any individual's internal reasoning. It is per timeline branch, is restored with a checkpoint, and is never silently rewritten.

### 10.3 Private replay journal — part of each individual's private data

Per decision cycle: inputs considered, record IDs retrieved, the path taken, the proposal received from the Shared Brain (the recorded model output), the validation result and the action. It exists so that a run can be replayed exactly and so that evaluators can attribute decisions to state (AT-IB-01).

- It is private to the individual, stored with its brain store, and readable only by its controller and by authorized evaluators, whose access is itself audited.
- It is within deletion scope (§6.6).
- Retention is bounded by policy; it is not kept indefinitely merely for completeness.

### 10.4 Telemetry

The required telemetry of master §21.1 is met by these three records together: counts, types, timings, versions and decisions from the audit log and metrics; world events from the ledger; decision detail from the private journal under evaluator access.

## 11. Time, checkpoints and branches (FD-007, ADR-0006)

- **Simulation time** is a deterministic integer tick owned by the clock service. Every record and event carries it with a timeline ID.
- A **checkpoint** is a manifest for one tick of one timeline branch listing: the content hash of every individual brain store, the world ledger position and world state hash, the branch's **pinned Shared Brain release** (model file hash, capability version, knowledge version), its branch-scoped contributions, and the simulation-rule configuration hash.
- A checkpoint contains **no platform-plane data**: no safety policy, permissions, quotas, tombstones or audit entries.
- **Restore** replaces the simulation-plane stores with the checkpointed versions, then re-applies the platform plane as it stands now: tombstoned content is purged again, and current permissions, revocations and quotas take effect. Nothing with a later simulation time survives in the restored branch (TIME-002, TIME-004, AT-TIME-02, AT-TIME-04).

### Branch-pinned Shared Brain versions

1. Every branch records the exact Shared Brain release it uses.
2. A branch created from a checkpoint starts with the release pinned at that checkpoint.
3. A contribution made in a branch is branch-scoped by default.
4. It enters a broader release only through explicit review and promotion, with provenance naming the originating branch and the approval.
5. A Shared Brain update never silently rewrites an existing branch; moving a branch to a later release is an explicit, recorded migration.
6. Individual memories, goals, body state and world state are restored by the checkpoint rules above.
7. Platform-level safety controls, permission revocations, deletion decisions and resource limits are outside simulation time and cannot be undone by rewind or branching.
8. Deletion and privacy tombstones propagate to every branch and backup within the deletion policy.

Phase 1 builds the clock, the ledger, checkpoint and restore, the release pin in the manifest and the plane separation. Creating branches, branch-scoped contributions, promotion and migration are Phase 7.

## 12. Isolation and access

### 12.1 Access matrix

R = read, W = write, A = append, — = no access. "Own" means only the individual's own store.

| Store | Individual's controller | Shared Brain gateway | Administrator | Evaluator | Reviewer |
|---|---|---|---|---|---|
| Individual brain store | R W own | — | R; W by logged lifecycle operation only | R in tests | R |
| Shared knowledge | R via gateway | R; W only from the release process | R | R | R |
| Capability registry | — | R | R W by release | R | R |
| Model assets | — | R | R W by release | R | R |
| Contribution queue | A own proposals | R W | R W | R | R |
| Audit log | — | A | R | — | R |
| World and event ledger | — (perception only) | — | R | R in tests | R |
| Private replay journal (within the individual store) | R W own | — | R, audited | R in tests, audited | R, audited |
| Checkpoints | — | — | R W | R | R |
| Configuration and policy | — | R | R W | R | R |
| Evaluation store | **—** | **—** | R | R W | R |
| Secrets | — | named only | R W | — | — |

### 12.2 What an individual may tell another

Memory isolation stops B reading A's store. It does not stop A *saying* something. Disclosure in conversation is governed by `sensitivity`:

- When A's controller assembles context for a conversation with B, records whose sensitivity excludes B are **not retrieved**. What is not in context cannot be disclosed, whatever the model does (AT-SOC-04).
- Records marked shareable-on-request are retrievable but their use is a decision the controller logs.

### 12.3 Side channels through the Shared Brain runtime (issue G-06)

| Channel | Control |
|---|---|
| Prompt cache and saved slot state | Treated as the individual's private data: never restored into another individual's request; slot files stored with the individual's store and included in its deletion |
| Cross-request cache reuse | Only the common shared prefix may be reused across individuals; individual context follows it |
| Logs | Model inputs and outputs are logged to the administrator-only event log, not to any individual-readable location |
| Embedding index | One per individual store; the shared index contains shared knowledge only |
| Timing | Out of scope for the MVP; recorded as a known residual channel |

All of these are tested by AT-SB-04.

---

## 13. Lifecycle of data

| Operation | Rule | Requirement |
|---|---|---|
| Suspend / resume | Store is closed consistently and reopened; state hash unchanged | IBR-009 |
| Backup / restore | File-level copy of a consistent snapshot plus manifest | MEM-010, DATA-007 |
| Export / import | Self-describing archive of one individual: store, schema version, lineage reference, the Shared Brain version it last ran against | MEM-010 |
| Migration | Every store has a schema version; migrations are forward scripts with a tested reverse; an individual's records are never rewritten silently | G-14, IBR-009 |
| Shared Brain model change | Individual stores are untouched. Any trainable parameters tied to the old model are marked stale and regenerated from stored experience | SBR-008, issue C-11 |
| Archival | Individual stops running; store becomes read-only for administrators; lineage and history kept | DEV-010, SAFE-011 |
| Retention | Each record's policy sets decay and deletion; policies are configuration | MEM-009 |

**State hash.** A canonical hash over an individual's store contents in a fixed order, excluding wall-clock times and volatile caches. Tests use it to prove that an individual did or did not change.

---

## 14. Data quality

- **Duplicates:** detected on write in the shared store by normalized text and embedding similarity; in individual stores, repeated experience raises activation instead of creating a duplicate claim.
- **Conflicts:** recorded, not resolved by overwrite (§6.4).
- **Staleness:** shared items carry a review-by condition; stale items are flagged at retrieval (DATA-008).
- **External sources:** admitted only with a licence record and provenance; their content is data and cannot change instructions (DATA-002, DATA-005, CREA-004).

---

## 15. Physical layout — proposal for ADR-0003

```text
data/
├── individuals/<individual-id>/brain.db        one file per individual brain
│                               /slots/          runtime context state, private
├── shared/knowledge.db                          versions are immutable
│          /capabilities/
├── models/                                      read-only weights + manifest of hashes
├── audit/audit.log                              platform plane; append-only, hash-chained, content-free
├── tombstones.db                                platform plane; applied on every restore
├── ledger/<timeline>/events.log                 world and event ledger, per branch
├── checkpoints/<timeline>/<tick>/manifest.json
├── lineage.db
├── config/                                      policy, quotas; administrator-writable only
└── eval/                                        outside every individual's and the gateway's reach
```

One embedded-database file per individual is proposed because the file boundary is the isolation boundary, and backup, export, checkpoint and deletion become file operations. Alternatives to compare in ADR-0003: a server database with row-level security; a versioned database with native branching. The embedded engine's full-text search is mature; its vector extension is pre-1.0 and is a dependency risk.

**Sizing.** Not measured. An individual's store is expected to be megabytes at MVP scale, dominated by the decision history and episodic records; growth per simulated day is to be measured in Gate 1 (AT-IB-07, CPU-M-002).

---

## 16. Open questions

| # | Question | State |
|---|---|---|
| 1 | Forgetting only, or also deliberate distortion? | **Decided (FD-006):** forgetting only in the MVP |
| 2 | What deletion covers; what the audit keeps | **Decided (FD-006):** §6.6 and §10.1 |
| 3 | Does shared knowledge rewind with a timeline? | **Decided (FD-007):** branch-pinned releases, §11 |
| 4 | Is contributor consent modelled? What is the de-identification standard? | Open — founder; reviewer |
| 5 | May an individual introspect on its own replay journal? | Open — design, Phase 1; default no |
| 6 | Embedded files versus a server database; cryptographic erasure for backups | Open — ADR-0003 |
| 7 | Which activation and decay rule, with which parameters | Open — experiment in Phase 1 |
| 8 | Backup retention limit and replay-journal retention period | Open — founder, with ADR-0003 |

## 17. Verification

| Aspect | Tests |
|---|---|
| Envelope and class constraints | AT-MEM-01, AT-SB-09 |
| Isolation and side channels | AT-MEM-02, AT-SB-04, AT-SOC-04 |
| Retrieval quality, false recall, source attribution | AT-MEM-03 |
| Knowledge without episode; recollection guard | AT-MEM-04, AT-LANG-03 |
| Conflicts and corrections | AT-MEM-05, AT-LRN-04 |
| Forgetting and deletion | AT-MEM-06, AT-MEM-11 |
| Consolidation | AT-MEM-07, AT-MEM-09 |
| Backup, export, migration | AT-MEM-08, AT-ID-05 |
| Learning state and removal | AT-LRN-01, AT-LRN-09 |
| Contribution pipeline and versions | AT-SB-01, AT-SB-03, AT-SB-06 |
| Audit log, ledger and replay journal | AT-SAFE-06, AT-OBS-01, AT-OBS-02, AT-MEM-11 |
| Checkpoint, restore, plane separation, branch pinning | AT-TIME-01, AT-TIME-02, AT-TIME-04, AT-SB-10 |
| Persistence of the six D1 properties | AT-ID-02, AT-IB-01, AT-IB-02 |
