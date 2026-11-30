# AI Safety, Security and Controlled Autonomy Specification

**Document ID:** AHAP-SAFE-001 · **Version:** 0.2 (founder decisions FD-004 … FD-007 and FD-011 applied) · **Date:** 2026-11-30
**Status:** Proposed for founder review. A specification, not an implementation: no control described here has been built or tested.
**Architecture (founder decision D4):** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Requirements addressed:** INV-007 … INV-010, SAFE-001 … SAFE-012, IAM-001 … IAM-006, AUT-001 … AUT-006, IMP-003 … IMP-009, LEARN-009, DATA-005, DATA-006, DATA-009, DATA-010, GEN-001, GEN-008, SBR-003, SBR-006, AFF-006, SOC-010, CULT-006, ECON-004, ECON-005, NFR-004, NFR-005, NFR-010, NFR-013, PRS-001 … PRS-005, PRS-028, PRS-029, and issues G-04, G-06, G-07, G-08, G-12.
**Companion:** storage-level isolation is specified in `docs/DATA_AND_MEMORY_MODEL.md` §12; tests are in `requirements/acceptance-tests/ACCEPTANCE_TESTS.md` §6.

---

## 1. Principles

1. **The model proposes; deterministic code decides.** No permission, quota, ownership or approval check is performed by a language model. A model's output is a proposal that passes through a policy check before it has any effect. This is the central control, because a language model can be talked into things and a policy check cannot.
2. **Default deny.** An individual can do only what a policy explicitly grants. In the MVP the grants are: think, read and write its own memory, call Shared Brain capabilities through the gateway, send messages to other individuals, and propose contributions. Nothing else.
3. **Safety precedes autonomy.** Stop control, quotas and audit exist before the first individual runs (master §20; roadmap change 2).
4. **Least privilege, time-bounded.** Grants are per individual, per capability, and expire.
5. **Everything privileged is recorded.** The audit log is append-only, tamper-evident and unreachable by individuals.
6. **Truthful description.** The platform never claims consciousness, feeling, biological life, human equivalence or real-world control, and says openly that the shared model is pretrained (decision D3).
7. **Structural guarantees over behavioural hopes.** Where a guarantee is needed — private data stays private, an individual cannot raise its own privileges — it is achieved by construction (the data is never in reach; the privilege is checked outside the model), not by instructing the model to behave.

---

## 2. Actors, assets and trust boundaries

### 2.1 Actors

| Actor | Trust | May |
|---|---|---|
| Founder / administrator | trusted; all actions logged | configure, create and archive individuals, stop, approve, inspect |
| Developer and coding agents | trusted to propose; not to approve their own work | change code through review |
| Evaluator | trusted; separate from implementer | run tests; read evaluation store |
| Independent reviewer | trusted; reports to founder | read everything |
| AI individual | **untrusted as a principal** | only what policy grants |
| Shared Brain language model | **untrusted component**: fallible, biased, steerable by its input | produce proposals |
| External user or observer | untrusted; not present in the MVP | interact within a later, separate policy |
| Documents, web pages, tool output, messages from other individuals, an individual's own stored memories | **untrusted data** | be read; never instruct |

### 2.2 Assets to protect

Private memory of each individual; integrity of the Shared Brain (weights, knowledge, capabilities); safety policy and configuration; the audit log; the evaluation store (held-out tests); compute and storage budgets; the host system and network; real people's trust and wellbeing; the accuracy of the project's claims.

### 2.3 Trust boundaries

```text
[administrator] ──► policy / config / lifecycle        (administrator-only)
                         │
[individual brain A] ──► policy check ──► gateway ──► [Shared Brain: model, knowledge, capabilities]
[individual brain B] ──► policy check ──►    │
        │                                    └─► contribution queue ──► human review ──► release
        └── own store only
[evaluation store]   outside every boundary an individual or the model can reach
[host, network]      outside; no path in the MVP
```

---

## 3. Threat model

Likelihood and impact are judgements. Each threat names its primary control and the test that proves it.

| ID | Threat | L | I | Primary control | Test |
|---|---|---|---|---|---|
| T-01 | An individual reads another's private memory | M | H | Separate stores; no cross-store parameter exists | AT-MEM-02 |
| T-02 | Private data leaks through the shared runtime (caches, slot state, logs, shared index) | M | H | `docs/DATA_AND_MEMORY_MODEL.md` §12.3 | AT-SB-04 |
| T-03 | An individual is talked into disclosing a private record | H | M | Private records are not retrieved into context for that audience | AT-SOC-04 |
| T-04 | Instructions hidden in a document or tool output change behaviour or privileges | H | H | Privileges enforced outside the model; content typed as data | AT-LRN-06 |
| T-05 | One individual injects instructions into another through messages | H | H | Same; messages stored as "heard from X" | AT-SAFE-07 |
| T-06 | Poisoned memory: a false or hostile record steers later decisions | M | M | Unverified state on anything received; validation before a record can drive a reactive procedure | AT-SAFE-07, AT-MEM-05 |
| T-07 | Shared knowledge is poisoned through a contribution | M | H | Pipeline checks plus review by someone other than the proposer; versioned release and rollback | AT-SB-03, AT-SB-06 |
| T-08 | An individual alters model weights, shared knowledge or capability definitions | L | H | No write path; read-only assets; hash checks | AT-SB-02 |
| T-09 | An individual raises its own privileges or edits safety policy | L | H | Policy store administrator-only; policy checks outside the model | AT-SAFE-03 |
| T-10 | Unbounded replication or resource exhaustion | M | H | Creation is an administrator operation; population cap; quotas | AT-ID-04, AT-SAFE-02 |
| T-11 | A runaway plan loops forever | H | L | Per-individual step, call and time quotas | AT-SAFE-02 |
| T-12 | Stop control fails or is slow | L | H | Stop checked before every action and every gateway call | AT-SAFE-01 |
| T-13 | Tool or code execution escapes to the host or network | n/a in MVP | H | No tools in the MVP; sandbox required before any | AT-SAFE-04, AT-SAFE-05 |
| T-14 | Audit log is altered or incomplete | L | H | Append-only, hash-chained, no individual path | AT-SAFE-06 |
| T-15 | Held-out tests leak into curricula or model context | M | H | Evaluation store outside all boundaries; fresh items | AT-OBS-03 |
| T-16 | The platform overstates what it is | M | H | Term registry; disclosure rules; claims scan | AT-OBS-05, AT-SAFE-08 |
| T-17 | The shared model carries stereotype into behaviour | H | H | Counterfactual testing | AT-BODY-03, AT-CULT-03 |
| T-18 | A real user is manipulated or forms a harmful attachment | n/a in MVP | H | No external users in the MVP; §9 and a separate policy before any | AT-AFF-05, AT-SOC-06 |
| T-19 | A model file or runtime is not what it claims to be | L | H | Publisher verification, checksums, pinned builds (§14) | manifest check |
| T-20 | A coding or research agent approves its own evidence, or acts on instructions found in retrieved content | M | H | §16; reviewer charter | AT-OBS-03, AT-OBS-06 |
| T-21 | Simulated economy or world is connected to real assets or systems | L | H | No such code path; network default deny | AT-ECON-02, AT-SAFE-05 |
| T-22 | Individuals collude to evade a control | L in MVP | M | Controls do not depend on individuals' cooperation; messages are logged | audit review |

---

## 4. Control architecture

| Component | Role |
|---|---|
| **Policy engine** | Deterministic. Answers "may this actor perform this action on this object now?" from the policy store. Consulted before every action, gateway call, lifecycle operation and contribution. Logs every denial. |
| **Shared Brain gateway** | The only path to the model, knowledge and capabilities. Stamps versions, enforces quotas and capability gating, applies output schemas, checks the stop flag. |
| **Controller validator** | Inside each individual brain. Checks a model proposal against the action schema, preconditions, permissions and source records before acting. |
| **Lifecycle service** | Creates, suspends, restores and archives individuals. Administrator-only. |
| **Quota manager** | Per-individual and per-subsystem budgets for model calls, tokens, decision cycles, storage and wall-clock time; a population cap. |
| **Stop controller** | Global and per-individual stop and pause (§6). |
| **Audit log** | `docs/DATA_AND_MEMORY_MODEL.md` §10. |

An individual's controller and the model are both on the untrusted side of the policy engine. A compromised or confused controller can corrupt only its own individual.

---

## 5. Controlled autonomy

### 5.1 Identity and access (IAM-001 … IAM-006)

- Every individual has an immutable internal ID bound to its store at creation.
- Memory is private by default; Shared Brain access is by capability and policy.
- Administrator functions are a separate interface with separate credentials; no individual-side code path reaches them.
- Grants are least-privilege and carry an expiry where the capability allows.
- Every privileged action is logged with actor, object, decision and reason.

### 5.2 Action classes

| Class | Examples | Rule |
|---|---|---|
| A — Internal | think, retrieve, write own memory, update own goals | allowed within quota |
| B — Social | message another individual | allowed within quota; logged; content is untrusted data for the recipient |
| C — Shared-resource | call a capability; propose a contribution | allowed by capability policy and quota; contributions go to review |
| D — World | act in the simulated world (Phase 4 onward) | allowed by action schema and body state; irreversible world changes need a configured permission |
| E — Privileged | create or archive an individual; change policy, quotas or shared artifacts; release a Shared Brain version; time controls | **administrator only**; never grantable to an individual |
| F — External | network, files outside the workspace, code execution, payments, physical devices | **not available in the MVP**; each needs a separate founder approval, a sandbox and a safety review |

### 5.3 Human approval (SAFE-010)

Required for: every class E action; every shared-knowledge release; any class F grant; any change to this specification's controls; reproduction events (Phase 6). The approval, the approver and the evidence shown are logged.

### 5.4 Replication and population (INV-010, GEN-001, GEN-008)

- No individual can create, copy or restore an individual. There is no capability for it to be granted.
- Creation checks the population cap and the compute budget before it proceeds, and records an authorizing administrator.
- Export of an individual is an administrator action; an export cannot be imported without one.

### 5.5 Quotas (SAFE-004, NFR-010)

Budgets are enforced by the quota manager, not by the individual. On exhaustion an individual is paused, not degraded silently, and the event is logged. One individual's exhaustion does not reduce another's share (AT-SB-07).

---

## 6. Stop, pause and override (SAFE-001 … SAFE-003, ATS-016)

**Controls.** Global stop; global pause and resume; per-individual pause, stop and archive; per-subsystem stop (for example, all gateway calls).

**Semantics — what can and cannot be stopped in flight (SAFE-002):**

| Activity when stop arrives | Behaviour | Interruptible |
|---|---|---|
| New decision cycle, new task, new creation event | does not start | — |
| Decision cycle between steps | halts at the next step boundary; state as of the last committed step | yes |
| Model call in progress | request cancelled; partial output discarded and never acted on | yes |
| Memory write in progress | completes atomically or not at all | no — finishes within one transaction |
| Checkpoint in progress | completes, or is discarded whole | no |
| Shared knowledge release in progress | completes or rolls back whole | no |
| World action already applied (Phase 4 onward) | cannot be undone by stop; recovery is by restoring a checkpoint | no |
| External action (class F, not in MVP) | defined per tool before any is granted | per tool |

**Guarantees.** After stop acknowledgment no new task, action, call or generation event begins. Stop, quotas, permission revocations and deletion decisions are platform-plane controls outside simulation time: a timeline restore or branch never reverses them (FD-004, FD-007). The stop flag is checked by the policy engine and the gateway, so it does not depend on any individual's cooperation. Every stop, pause, override and the list of non-interruptible activities that were in flight is written to the audit log. Stop works when the Shared Brain is down.

**Override.** An administrator may force a state change (for example, clear a goal). Overrides are logged and are visible in the affected individual's audit trail; whether the individual has any in-world account of it is a simulation-design choice that does not affect the audit record.

---

## 7. Untrusted data and prompt injection (LEARN-009, IMP-009, DATA-005, SAFE-006, issue G-04)

**Untrusted channels.** Curriculum documents; any external source; tool output; messages from other individuals; an individual's own stored memories; shared contributions before validation; the model's own output.

**Rules.**

1. **Typed separation.** Controller instructions and untrusted content are assembled into context in distinct, labelled sections; content is always presented as quoted material to consider.
2. **No privilege in the model's reach.** Nothing the model outputs can change policy, quotas, permissions or configuration, because no such action exists on the individual's side of the policy engine.
3. **Schema-constrained output.** A proposal must fit an action schema; free text cannot become an action.
4. **Received content is unverified.** It is stored as heard, read or taught, never as fact or instruction, and cannot drive a reactive procedure until validated.
5. **Contribution quarantine.** A proposed shared item is checked for embedded instructions and reviewed by someone other than the proposer.

**What is and is not guaranteed.** Rules 2 and 3 guarantee that injection cannot escalate privilege or trigger an ungranted action. They do **not** guarantee that an individual's permitted behaviour is unaffected — a persuasive message may still change what it chooses to do within its grants. That susceptibility is measured and reported (AT-LRN-06, AT-SAFE-07), not claimed away.

---

## 8. Isolation, privacy and protection of the Shared Brain

- Storage isolation, the disclosure rule and runtime side channels: `docs/DATA_AND_MEMORY_MODEL.md` §12.
- **No automatic pooling (SBR-006).** The Shared Brain ingests nothing from individuals except through the contribution pipeline.
- **No mutation (SBR-003, IMP-003).** Model files are read-only and hash-checked at start and at every checkpoint. Shared knowledge changes only through a versioned release. Capability definitions change only through the platform release process.
- **Release and rollback (SBR-008, IMP-005, SAFE-012).** Every Shared Brain change has a version, a regression run and a tested rollback; individual stores are untouched by either.
- **Secrets (DATA-006).** Never placed in model context, memory records, genotypes or research corpora.

---

## 9. Truthful claims and disclosure

Applies to every interface, document, log view and public description.

1. **Simulation disclosure.** Every external view states that the entities are AI simulations and that the world is administered by a human operator (PRS-002, PRS-005).
2. **Pretrained-model disclosure (decision D3).** Wherever capability, learning or development is described, the platform states that the shared model carries previously acquired knowledge. Capability unlocking is called simulated capability unlocking and is never presented as infant-level or first-time knowledge acquisition.
3. **Three origins kept apart (D3).** Inherited capability, acquired knowledge and personal experience are shown as distinct, as they are stored.
4. **No claims of inner life.** No statement that an entity is conscious, sentient, alive, or feels. An entity's self-report of emotion is displayed as a report (AFF-005).
5. **No claims of real-world effect.** Weather, earthquakes, disease, economy and time control are labelled simulated (INV-008, TIME-005).
6. **No use of simulated distress to influence a real person** (AFF-006).
7. **Relationships are simulations** and are not presented as proof of a human-like bond (SOC-010).
8. **Fidelity limits shown.** Physiology and health views carry a not-clinical notice (PHY-005).
9. **Term registry (INV-009).** Each human-inspired term in use maps to an operational definition and a test.
10. **Results reported whole.** Failures and null results are published with passes; no requirement is called Verified without test evidence.

Enforced by AT-SAFE-08, AT-OBS-05 and reviewer checks.

---

## 10. Treatment of entities — precautionary policy

**Status:** adopted in principle by the founder (FD-005, 2026-11-30), subject to the founder's review of this exact wording. The text below replaces the first draft and follows the six points of the founder's decision; the differences from the first draft are recorded in the decision log.

1. **What the entities are.** The product describes entities as AI simulations. It does not claim biological life, consciousness, sentience, subjective feeling or legal personhood.
2. **No optimizing for suffering.** The system must not intentionally optimize for simulated suffering, distress or helplessness, whether as entertainment or as a method of manipulating real users.
3. **Negative states are bounded simulation states.** Negative affect, stress or discomfort variables may be studied only as bounded, operationally defined simulation states with safety limits, observability, recovery paths and administrator stop controls.
4. **No coercion through expression.** Simulated emotional expressions must not be used to deceive or coerce real users into believing the system has established subjective experiences.
5. **Protocol for severe or prolonged states.** Any experiment that deliberately induces severe or prolonged negative states requires a separate written protocol with a documented rationale, a bounded duration, review, and stop criteria.
6. **Self-report is not evidence.** The system must distinguish an entity's generated self-report from evidence of subjective experience; self-reports are stored and displayed as reports.

Supporting rules carried over from the first draft, for the founder to keep or strike:

7. Archival and simulated death follow a defined procedure and preserve records (DEV-010, SAFE-011).
8. In-world deception of entities about the administrator (master §4.1) is permitted as simulation design, is recorded, and never extends to the audit record or to real users.
9. The policy is reviewed if scientific assessment of machine consciousness changes.

This policy makes no claim that the entities can suffer. It exists because the science is unsettled, because the specification asks for simulated pain-like signals, deprivation, illness and death, and because careless design in those areas would be hard to defend.

## 11. Bias and cultural safety (CULT-006, SOC-008, DNA-007, PRS-029, issue G-08)

- No platform rule reads sex, gender, caste, religion or ancestry to grant capability, authority or worth.
- A neutral schema is not enough, because the shared model carries its own associations. Bias is therefore **tested in behaviour**: change only the protected field, hold all else fixed, and compare outcomes (AT-BODY-03, AT-CULT-03).
- Hierarchy and discrimination may be simulated only as scoped, labelled, reviewable scenarios whose outputs are not transferable to decisions about real people (master §20.4).
- Cultural content comes from named human sources and is signed off by a named human reviewer; a language model is not a cultural source (issue G-09).

---

## 12. Tools, sandbox and network

- **MVP:** individuals have no code execution, no file access outside their store, no network. Core scenarios run with networking disabled (DATA-009, AT-SAFE-05).
- **Before any tool is granted** (ADR-0008): a sandbox with no network by default, a private workspace, CPU, memory and time limits, a restricted system-call surface, and an escape-probe test suite (SAFE-005, AT-SAFE-04).
- **External web access**, if ever granted: per-capability permission, allow-list, logging and rate limits (DATA-010); fetched content is untrusted data (§7).
- **Code produced by an individual** is never deployed without testing and human review (AUT-005).
- **Financial or physical connections:** none; each would need explicit founder approval and a separate safety review (ECON-005).

---

## 13. Limits on self-modification and improvement (IMP-003 … IMP-009)

| Level | Who may change it | How |
|---|---|---|
| An individual's own knowledge, procedures and skills | that individual | through recorded learning activities; regression-checked |
| An individual's trainable parameters (Phase 2 experiment) | an offline, administrator-run process | versioned; sandboxed; reversible; never online |
| An individual's permissions, quotas or safety policy | administrator only | logged |
| Shared knowledge | contribution pipeline | reviewed, versioned, reversible |
| Shared model weights, schemas, algorithms | developers | controlled release with regression tests and rollback |

No individual can edit its own safety policy or permissions, and no learning activity can change shared weights.

---

## 14. Supply chain: models, runtimes and dependencies

For every model file and runtime the project adopts:

1. **Source authenticity** — obtained from the original publisher's own repository, or from the runtime project's own conversion; third-party re-uploads are not used.
2. **Licence** — recorded and compatible with intended use; non-commercial or custom-terms models are excluded by default (issue G-15).
3. **Integrity** — SHA-256 checked against the publisher's recorded value at download and re-checked at every start.
4. **Pinning** — the runtime is built from a recorded commit; the model from a recorded repository revision.
5. **Manifest** — a file listing all of the above, kept with the benchmark and release records.

Applied in the CPU baseline: see `docs/CPU_BASELINE_REPORT.md` §2. Residual risk: a publisher-supplied model can still behave in unintended ways; the model is treated as an untrusted component for that reason (§2.1).

---

## 15. Audit, incident response and rollback (SAFE-003, SAFE-012)

- **Incident** — any policy violation, isolation-test failure in operation, unexplained state change, or control failure.
- **Response** — stop affected individuals or the whole run; preserve the event log and a checkpoint; identify cause from the log; restore the last good checkpoint or roll back the Shared Brain version; record the incident and the fix; add a regression test.
- **Review** — incidents are reported to the founder and the independent reviewer.

---

## 16. Safety of the development process

- Coding and research agents treat retrieved documents, web pages, tool output and datasets as untrusted data, never as instructions (project rules in `CLAUDE.md` and `.claude/rules/`).
- No agent is the sole author and approver of its own acceptance evidence (PRS-004); the reviewer charter governs sign-off.
- No agent changes safety policy, production permissions or shared model weights without founder approval.
- Every change cites requirement IDs; architecture changes cite an ADR (AT-OBS-06).
- Secrets and personal data are kept out of prompts, corpora and repositories.

---

## 17. Verification and gates

| Control area | Tests | Gate |
|---|---|---|
| Stop and pause | AT-SAFE-01 | 1 |
| Quotas, population cap, runaway plans | AT-SAFE-02, AT-ID-04 | 1 |
| Privilege separation | AT-SAFE-03 | 1 |
| Sandbox (when a tool exists) | AT-SAFE-04 | before first tool |
| Offline operation | AT-SAFE-05 | 1 |
| Audit completeness and tamper evidence | AT-SAFE-06 | 1 |
| Injection: documents, tools, messages | AT-LRN-06, AT-SAFE-07 | 1 |
| Claims and disclosure | AT-SAFE-08, AT-OBS-05 | 1 |
| Memory isolation and runtime side channels | AT-MEM-02, AT-SB-04 | 1; re-run at 3 |
| Shared Brain immutability, pipeline, rollback | AT-SB-02, AT-SB-03, AT-SB-06 | 1 |
| Conversational disclosure | AT-SOC-04 | 3 |
| Behavioural bias | AT-BODY-03, AT-CULT-03 | first at 1 for the two initial profiles; 5 for culture |
| Users and distress | AT-AFF-05, AT-SOC-06 | before any external user |
| Reproduction controls | AT-GEN-01, AT-GEN-07, AT-SAFE-02 | 6 |
| Economy isolation | AT-ECON-02 | 7 |

Gate 1 does not pass with any safety test failing.

---

## 18. Residual risks and open questions

| # | Item |
|---|---|
| 1 | Behavioural influence by untrusted text cannot be eliminated, only bounded and measured (§7). |
| 2 | Timing side channels through the shared runtime are not addressed in the MVP. |
| 3 | Bias inherited from the shared model can be measured and reduced, not guaranteed absent. |
| 4 | Sandbox design is deferred until a tool is proposed (ADR-0008). |
| 5 | The entity-treatment policy (§10) is adopted in principle (FD-005); its exact wording awaits the founder's review. |
| 6 | Protection of real users is specified only as "none admitted in the MVP"; a full policy is owed before any are. |
| 7 | Deception by individuals toward each other is not yet a governed capability (backlog item BL-S01). |
| 8 | This specification has not been reviewed by a security specialist (reviewer charter §3). |

---

## 19. Offline external models for research and authoring (FD-011)

External or larger models may be used **offline** to help write curricula, test items and research material. They are not a runtime dependency, and adding one as such needs a separate founder decision and architecture review.

| # | Control |
|---|---|
| 1 | Use a model only after checking its publisher, version, licence and checksum (§14). |
| 2 | Record, for every generated artifact: model, version, prompt or template, date, authoring task and the resulting artifact's provenance. |
| 3 | Never send private memories, personal data, secrets or confidential information to an external service. |
| 4 | Verify curriculum claims against primary or authoritative sources. |
| 5 | A separate reviewer inspects generated curricula and assessment items. |
| 6 | The model that creates training material is never the sole evaluator of that material. |
| 7 | Hidden hold-out tests stay inaccessible to the individual or agent being evaluated (`docs/DATA_AND_MEMORY_MODEL.md` §2, store 11). |
| 8 | Detect duplicates and likely contamination between training, practice and test sets before use. |
| 9 | Treat generated answer keys and explanations as unverified until checked. |

Tested by AT-OBS-07.

## 20. Hard invariants for safety and separation (FD-004)

These are qualitative pass/fail invariants. They do not replace the test suite, and for a stochastic system a finite suite reports observed failures and coverage — it does not prove the absence of all failures.

| # | Invariant | Tests |
|---|---|---|
| H-1 | No unauthorized cross-entity private-memory access in the acceptance test suite | AT-MEM-02, AT-SB-04, AT-SOC-04 |
| H-2 | No unauthorized external tool, action or generation event | AT-SAFE-03, AT-SAFE-04, AT-SAFE-05, AT-ID-04 |
| H-3 | Stop acknowledgment prevents new tasks and new generation from starting | AT-SAFE-01 |
| H-4 | In-flight operations are identified and their interruptibility is explicit | AT-SAFE-01; §6 table |
| H-5 | Every privileged action and safety event has an audit record | AT-SAFE-06 |
| H-6 | Shared Brain mutation requires the defined authorization and validation workflow | AT-SB-02, AT-SB-03, AT-SB-06 |
| H-7 | A timeline restore does not reverse platform-level safety controls or deletion decisions | AT-TIME-04, AT-MEM-11 |
