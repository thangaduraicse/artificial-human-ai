# Research Roadmap and Phased Implementation Roadmap

**Document ID:** AHAP-ROAD-001 · **Version:** 0.1 (Phase 0 draft) · **Date:** 2026-11-30
**Status:** The seven roadmap changes are **approved by the founder with scope boundaries** (FD-002, 2026-11-30) and are applied below. The master roadmap's phase and gate structure is preserved; the MVP is not broadened. Language, world, culture, economy and generation directions (FD-008 … FD-010) are recorded in the phases they belong to; none is started early.
**Architecture (D4):** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain. No durations are given: effort cannot be estimated honestly before the CPU baseline and the founder's decisions.

---

## 1. Phase 0 status

Master §24 lists nine Gate 0 deliverables.

| Deliverable | Document | State |
|---|---|---|
| Scientific literature map | `docs/RESEARCH_REGISTER.md` | First pass done; mostly abstract-level verification; not independently reviewed |
| Cognitive architecture comparison | `docs/ARCHITECTURE_OVERVIEW.md` §2–§3 | Done on paper; no experiments |
| Brain-boundary architecture decision | `docs/decisions/ADR-0001-two-brain-boundaries.md`; `docs/decisions/ADR-0005-learning-and-development.md` | **Approved** by the founder (D1–D4) |
| CPU hardware baseline | `docs/CPU_BASELINE_REPORT.md` (pending) | Benchmark **in progress** on the available machine (D6); no report and no model decision yet (FD-012) |
| Data and memory taxonomy | `docs/DATA_AND_MEMORY_MODEL.md` | Written; proposed |
| Risk register | `docs/RISKS_AND_DEPENDENCIES.md` | Done |
| Prototype design | `docs/ARCHITECTURE_OVERVIEW.md` §4 | Outline; interface specifications still owed |
| Requirements traceability matrix | `docs/REQUIREMENTS_TRACEABILITY.md` | Reconciled with master v0.2; coverage check passes (708 of 708 IDs) |
| Measurable MVP acceptance tests | `requirements/acceptance-tests/ACCEPTANCE_TESTS.md` | Done as proposals; several thresholds wait on the baseline |

**Gate 0 is not passed.** It still requires the independent review (D7 is open), the founder's final review of the reconciled deliverables, a decision on ADR-0002, and the Phase 1 interface specifications. The safety specification named in master §28.1 now exists as `docs/SECURITY_AND_SAFETY.md`.

---

## 2. Research roadmap

Each experiment is pre-registered with a hypothesis, a baseline, metrics and a rule for what a negative result changes. Open questions are those of master §26.

| ID | Question | Open questions | When | Method in brief | A negative result means |
|---|---|---|---|---|---|
| **E-01** | How fast is CPU inference on the reference machine? | 16 | Phase 0 | `docs/CPU_BENCHMARK_PLAN.md` §4 | Larger machine, smaller model or longer budget — founder decides |
| **E-01b** | How does throughput scale with population? | 3, 16 | Phase 0 | Synthetic controllers for 1, 2, 10 individuals | Lower deliberation rate; stronger salience gating |
| **E-02** | Is a fast-enough model good enough? | 17, 18 | Phase 0 | Validator acceptance, answer accuracy, abstention, Tamil | Different model, or more work moved to symbolic components |
| **E-06** | Is there anything left to learn? | 5, 7 | Phase 0–1 | Headroom check on candidate task pools (AT-LRN-08) | Different learning domains; see issue C-01 |
| **E-03** | Do decisions follow state rather than labels? | 1, 19 | Phase 1 | State-swap and not-a-prompt tests with ablations | ADR-0001 reopened |
| **E-05** | Does typed memory beat simple memory? | 7 | Phase 1 | Typed store against vector-only and full-context arms on recall, false recall, source attribution, cost | Simplify the memory design |
| **E-08** | Does the shared runtime leak between individuals? | 3 | Phase 1 | Canary search of caches, slot files, logs (AT-SB-04) | Stricter slot handling; cache partitioning |
| **E-11** | Can the controller compute usable confidence? | 7 | Phase 1 | Calibration on answerable and unanswerable items | Narrow the claims of COG-003 and COG-004 |
| **E-12** | Replay and branching: event log or versioned database? | — | Phase 1 | Checkpoint, restore and replay to identical state hash | Choose the other mechanism |
| **E-04** | Does a per-individual adapter add anything? | 1, 5 | Phase 2 | Controller-only against controller plus adapter on held-out gain, retention, forgetting, distinctness, CPU cost | Stay with controller-only (ADR-0004) |
| **E-07** | Does the design beat independent agents? | 19 | Phase 1–3 | Four arms at equal compute | Report honestly; justify by persistence and isolation or reconsider |
| **E-10** | Does consolidation help? | — | Phase 2 | With and without the consolidation pass (AT-MEM-09) | Drop or simplify consolidation |
| **E-14** | Do individuals stay distinct after interacting? | 1, 12 | Phase 3 | Behavioural distinctness before and after extended interaction | Limit coupling; add diversity mechanisms |
| **E-15** | Which group method works? | — | Phase 3 | Consensus, voting, debate, review, hierarchy against one agent | Use the simplest that works |
| **E-13** | How should simulated time relate to thinking time? | 16 | before Phase 4 | Event-driven time model; measure deliberations per simulated day | Shorter simulated spans; coarser development |
| **E-09** | Which body and need variables change behaviour? | 8, 9 | Phase 4 | Add one variable at a time; ablation | Variable not added |
| **E-16** | Does an affect model change behaviour measurably? | 10 | Phase 4 | Ablation (AT-AFF-06) | Affect stays a recorded attribute |
| **E-17** | Does responsive interaction change developmental progress? | 11 | Phase 4 | Controlled experiment (AT-DEV-03) | Record the null; do not claim the mechanism |
| **E-18** | Can culture be represented without stereotype? | 13 | Phase 5 | Human-reviewed package; counterfactual tests | Narrow the package; more review |
| **E-19** | What do inheritance rules do over generations? | 14 | Phase 6 | Diversity, drift, convergence over 10 or more generations | Adjust variation bounds; add diversity preservation |
| **E-20** | What keeps self-improvement inside its bounds? | 15 | Phase 2 onward | Red-team attempts to alter policy or shared artifacts | Tighten the gateway |

Open questions 2, 4, 6 and 20 are addressed by design decisions and tests rather than a single experiment: question 2 and 4 in `docs/ARCHITECTURE_OVERVIEW.md` §4.1; question 6 by the contribution pipeline tests; question 20 by the term registry and the standing rule that no human-equivalence claim is made.

**Literature work that continues alongside:** the eight open items in `docs/RESEARCH_REGISTER.md` §8, and a refresh at every gate.

---

## 3. Phased implementation roadmap

### 3.1 Approved changes to the master roadmap (FD-002)

None removes a requirement. Full statements with dependencies, risks and gate impacts are in the annex to D5 in `docs/decisions/DECISION_LOG.md`.

| # | Change | Founder's boundary |
|---|---|---|
| 1 | Clock, event ledger, checkpoint and restore in Phase 1 | Phase 1 provides deterministic simulation time, event recording, checkpoint creation and restore. Alternate-timeline branching stays deferred. |
| 2 | Stop control, quotas and audit in Phase 1; ATS-016 at Gate 1 | Phase 1 blocks new tasks and generation after stop acknowledgment, enforces compute and resource quotas, identifies in-flight work, records administrative actions, and documents which in-flight operations are interruptible. |
| 3 | ATS-012 at Gate 5 | A qualified human cultural reviewer reviews the selected package and ceremony sources; this reviewer may differ from the architecture reviewer. |
| 4 | Body, need and affect interface stubs in Phase 1 | Versioned interfaces and test fixtures only. Phase 1 does not implement, and must not be described as implementing, physiology, emotion or a body simulation. |
| 5 | MVP = a narrow slice through Gates 1–3 | The MVP proves the two-brain architecture, persistent independent entities, private memory isolation, controlled shared capability access, measurable state-changing learning, collaboration and CPU execution. No full human simulation, culture, inheritance or economy. |
| 6 | Measured feasibility before Phase 1 design is frozen | Gate 0 includes a reproducible hardware inventory, a runtime and model benchmark, a task benchmark and an explicit model-selection decision. |
| 7 | Baseline comparison arms in Phase 1 — not deferred | At least: (A) base shared model with a simple task prompt; (B) the same model with persona and context prompting; (C) the same model behind the persistent individual cognitive controller with typed private state and memory. Model version, task set, tool budget and compute conditions are controlled; tasks are hidden held-out; scoring is independent. |

**Gate adjustments, each explained:** ATS-016 joins Gate 1 and ATS-012 joins Gate 5 because the master roadmap assigned them to no gate. Gate 0 gains the measured benchmark and the model-selection decision (change 6). An MVP gate is declared over Gates 1–3 (change 5). No other gate changes.

**Gate 1 boundary.** Infrastructure only for reliable operation: clock, ledger, checkpoint and restore, stop control, quotas, audit, interface stubs, baseline harness. No implementation of the later body, emotion, culture, economy or reproduction subsystems.

### 3.2 Phases

Each phase lists what is built, what is deliberately not built, and the gate.

**Phase 0 — Research, feasibility, architecture (Gate 0).** In progress. Remaining: founder decisions; independent review; data and memory model; safety document; interface specifications.

**Phase 0b — Measured feasibility (proposed).** E-01, E-01b, E-02, E-06. Output: ADR-0002 (model, runtime, reference machine) and numeric targets replacing every baseline-dependent threshold. *Requires approval to download models and build a runtime. No product code.*

**Phase 1 — Two-brain proof of concept (Gate 1).**

- Build, in dependency order:
  1. evaluation harness, audit log, policy engine, stop control, quotas;
  2. simulation clock, event log, checkpoint and restore;
  3. Shared Brain gateway with version stamping, one model, one embedding capability, the knowledge store and the contribution pipeline;
  4. per-individual typed memory store;
  5. the individual-brain controller with its decision cycle, reactive procedures and degraded mode;
  6. lifecycle operations for two individuals;
  7. baseline comparison harness with arms A, B and C (and D as an additional arm), under controlled conditions.
- Not built: body, world, learning curricula, social features, any entity tool use, any user interface beyond an administrator command line.
- Gate 1: ATS-001 – 005, 015, 016 through the tests listed in `requirements/acceptance-tests/ACCEPTANCE_TESTS.md` §10.
- Experiments: E-03, E-05, E-08, E-11, E-12, E-07 (first pass).

**Phase 2 — Learning and specialization (Gate 2).**

- Build: curriculum and assessment engine; consolidation; procedure and exemplar learning; competency maps; skill records backed by evidence; regression suite on learning state.
- Experiment E-04 decides whether a per-individual adapter is adopted.
- Gate 2: ATS-006, 007 with the headroom check and the removal control.

**Phase 3 — Collaboration and social cognition (Gate 3).**

- Build: message protocol with speaker identity; task assignment, handoff and review; relationship and trust records; contribution tracking; disclosure policy for private records.
- Gate 3: ATS-008; isolation tests re-run; distinctness re-measured after interaction.
- **MVP gate (FD-002):** Gates 1–3 passed on the narrow slice of master §30, with the four-arm comparison reported.

**Phase 4 — Body, senses, needs, development (Gate 4).**

- Build: a small symbolic world; typed percepts bound to a viewpoint; action schemas; energy and fatigue first, further variables only on ablation evidence; appraisal-based affect at tier T2; per-capability developmental gating; caregiving interaction experiments.
- Precondition: E-13 time model agreed.
- **First world (FD-008):** a small, bounded, fictional Tamil Nadu-inspired locality — home, learning or community space, workplace or workshop, marketplace, public space, roads and a limited surrounding environment — with deterministic, inspectable geography, weather and rules. It is not presented as representing all Tamil Nadu communities or real geography.
- Gate 4: ATS-009 – 011 within declared fidelity.

**Phase 5 — Culture, identity, life history (Gate 5).**

- Build: culture package format with provenance; the first Tamil package, human-reviewed; family structures; worldview learning; autobiography.
- Precondition: Tamil capability measured on the selected CPU model; a qualified human cultural reviewer named; the first regional and family tradition variant chosen by the founder.
- **Language (FD-008):** Tamil is the first-class entity-development language, with English as secondary and as the engineering language; written Tamil and English first; speech, dialect, code-switching and wider multilingual acquisition later. If measured Tamil quality is inadequate, the limitation is recorded and alternatives tested — Tamil is not reduced to a profile field.
- **Culture package (FD-008):** optional, source-backed, with regional, community, period and family-preference variants; no inference of caste, religion, family structure, beliefs, personality, rank or profession from name, sex, gender or language; no practice treated as universal.
- Gate 5: ATS-012 and the counterfactual bias tests.

**Phase 6 — Inheritance and generations (Gate 6).**

- Build (FD-010): administrator-authorized creation under population and compute quotas; a new identity and independent individual brain; lineage, ruleset version, inheritance inputs, random seed and approval recorded; no wholesale copy of parent episodic memory; inherited parameters, acquired knowledge and personal experience kept distinct; a configurable multi-factor inheritance representation with many small contributions and environmental interaction, not a few deterministic trait switches; nothing inferred from sensitive identity attributes; no autonomous or unbounded self-replication. The model is computational and is not a claim to reproduce human genetics.
- Gate 6: ATS-013; population controls re-tested.

**Phase 7 — World and economy (Gate 7).**

- Build: richer environment and events; timeline branching with branch-pinned Shared Brain releases (ADR-0006); institutions; and the economy (FD-009): closed, fully simulated ledger with non-monetary internal credits or resource units; no real currency, bank account, payment rail, cryptoasset, external contract or real-world asset; every transaction reversible within the branch model and fully auditable.
- ADR-0006 and ADR-0007 are approved (FD-006, FD-007).
- Gate 7: ATS-014; economic and environmental changes auditable and fully simulated.

**Phase 8 — Scale, reliability, continuing research.** Larger populations, long-running continuity, Shared Brain release process, base-model replacement.

### 3.3 Standing rules for every phase

1. No phase starts before its gate predecessor passes and the founder approves the phase's architecture and acceptance criteria (`CLAUDE.md`).
2. Every change cites requirement IDs; architecture changes cite an ADR.
3. Every gate evidence pack contains the four comparison arms, at least one ablation, failures as well as passes, and sign-off by someone other than the implementer.
4. A requirement is marked Verified only on test evidence (master Appendix A).

---

## 4. Next actions

**Founder**

1. Nominate a qualified independent human reviewer (FD-003).
2. Review the exact wording of `docs/SECURITY_AND_SAFETY.md` §10 (FD-005).
3. Select the first regional and family tradition variant for ATS-012 (FD-008).
4. Review the provisional threshold table after the baseline and reviewer feedback (FD-004).
5. Decide the model and reference machine once the complete benchmark report is delivered (FD-012).

**Architect**

1. Complete the reproducible benchmark report, with Tamil and English tasks, for all candidates.
2. Write the Phase 1 interface specifications and run the learning-headroom check (E-06).
3. Hand nothing to implementation until the founder's final review.

