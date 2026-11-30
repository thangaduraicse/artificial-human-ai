# Architecture Overview — Alternatives and Recommendation

**Document ID:** AHAP-ARCH-001 · **Version:** 0.1 (Phase 0 draft) · **Date:** 2026-11-30
**Status:** The architecture direction is approved by the founder (decisions D1 and D4, 2026-11-30; ADR-0001), as are the definition of learning and the treatment of the pretrained model (D2, D3; ADR-0005). Storage, runtime and model choices remain proposals. Nothing is implemented.
**Architecture (D4):** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Requirements addressed:** INV-001 … INV-006, IBR-001 … IBR-012, SBR-001 … SBR-012, COG-001, COG-006, master §5.2, open questions 1–5, 16–19.
**Sources:** cited by author and year; full records and how far each was checked are in `docs/RESEARCH_REGISTER.md`.

---

## 1. What the two brains are, operationally

The master document leaves "brain" open (R-001). These are the definitions I propose the tests be written against.

**Individual brain.** A separately addressable, persistent process state belonging to one entity, consisting of:

1. identity record, goals, current plans and a bounded working memory;
2. a private, typed memory store with provenance;
3. a self-model and skill records backed by assessment evidence;
4. need, affect and trait variables with documented update rules;
5. a **controller**: a deterministic decision cycle that selects what to attend to, what to retrieve, whether to act reactively or deliberate, what to ask the Shared Brain, and whether to accept the answer;
6. learned parameters that change with experience (memory activations, procedure utilities, learned procedures, and optionally a small neural adapter).

It is "more than a prompt" only if it passes two tests: decisions follow recorded state rather than labels (AT-IB-01), and it beats a persona-prompt agent on cross-session memory, goal persistence and learning, with ablations removing each advantage (AT-IB-02).

**Shared Brain.** One versioned, governed service reached only through a gateway, consisting of:

1. a common language model, loaded once;
2. an embedding capability;
3. a registry of versioned capabilities, some neural and some not (planner, validators, calculators, curricula);
4. the validated shared knowledge store and shared skill library;
5. the contribution pipeline that is the only way anything enters (4).

It holds no individual's private memory and no per-individual state.

**Not a brain.** The language model's weights, a vector index, a prompt, a role label and the audit log are resources. None of them alone is either brain (master §3, §19, §28.4).

---

## 2. What the evidence says, in six findings

1. **A symbolic controller with typed memory is cheap and auditable, but cannot supply language or broad knowledge.** Soar and ACT-R implement decision cycles, typed long-term memories and activation-based forgetting without neural inference. Laird's own assessment lists unrestricted language, commonsense knowledge and unguided bootstrapping as gaps (Laird 2022; Anderson et al. 2004; Laird, Lebiere & Rosenbloom 2017).
2. **A language model works better as an untrusted proposer behind a controller than alone.** A Soar agent that filtered and repaired model output reached 77–94% task completion against 35–66% for prompting alone, with over 70% of raw responses unusable (Kirk et al. 2023, one small domain). Ordinary language models scored under 5% on obfuscated planning domains, while a classical planner solved all of them in a fraction of a second on CPU (Valmeekam et al. 2024). Only frontier-scale reasoning models rival planners (Corrêa et al. 2025), and those are not available on CPU.
3. **Persona prompts do not make stable, distinct individuals.** Instruction and persona drift appears within 8 dialogue rounds and decays toward the no-persona baseline over 100 or more (Li et al. 2024; Luz de Araujo et al. 2025). Questionnaire-measured "personality" is unreliable and dissociated from behaviour (Sühr et al. 2023; Gupta et al. 2023; Han et al. 2025). Populations on one model compress toward an average persona, and interaction erodes diversity further (Wang et al. 2025; Xiao et al. 2026; Chen et al. 2026).
4. **Learning without weight updates is real but needs quality gates.** Skill and workflow libraries give held-out and out-of-distribution gains (Wang et al. 2023 Voyager; Wang et al. 2024 Agent Workflow Memory; Zhou et al. 2025 Memento). Stored errors propagate unless writes are gated (Xiong et al. 2025). Weight editing degrades under sequential edits (Gupta et al. 2024), and sequential LoRA training accumulates damage (Shuttleworth et al. 2024).
5. **Structured memory is not automatically better than simple memory.** On current benchmarks, feeding the full history beat two commercial memory systems on accuracy and lost on latency; graph indexes help multi-hop questions, hurt simple ones and cost 10–100 times more to build (Chhikara et al. 2025; Gutiérrez et al. 2025; Wu et al. 2024 LongMemEval). No located study evaluates the master document's twelve memory classes.
6. **Cost is call frequency.** Every published population simulation located used cloud models. Reported costs fall about fifty-fold when a cheap layer handles routine behaviour and the model is called sparingly (Kaiya et al. 2023, compared with Park et al. 2023). CPU-only population simulation with a local model is unevidenced in the literature and is this project's own experiment.

---

## 3. Alternatives

### 3.1 Individual brain

| Option | Description | Maps to master §5.2 |
|---|---|---|
| **IB-1** Persona agent | Persona prompt and a private vector store over the shared model. | none — excluded by IBR-010, kept only as comparison arm B |
| **IB-2** Cognitive controller | Deterministic controller, typed memory, symbolic plan validation, learned non-neural parameters; the shared model proposes, the controller disposes. | hybrid cognitive |
| **IB-3** Controller plus personal adapter | IB-2 plus a small per-individual neural adapter (LoRA or steering vector) trained offline from the individual's own experience. | shared-model + hybrid |
| **IB-4** Personal neural model | Each individual owns a small model trained developmentally from its own input. | none of the three; the most literal "own brain" |
| **IB-5** Classical architecture | A Soar or ACT-R instance per individual; the shared model is a knowledge source. | hybrid cognitive (strict form) |

Comparison on the eight criteria of master §5.2. Ratings are my reading of the evidence, not measurements.

| Criterion | IB-1 | IB-2 | IB-3 | IB-4 | IB-5 |
|---|---|---|---|---|---|
| CPU cost per individual | lowest | low: kilobytes–megabytes of state, microseconds–milliseconds per reactive cycle | low at runtime; hours of CPU per training pass (one vendor report: 1.5 h for a 1B model on 32 cores) | very high: one model and one training process each | low |
| Latency | every step is a model call | most steps avoid the model | as IB-2, but requests with different adapters are not batched together (llama.cpp documentation) | small models are fast but weak | as IB-2 |
| Individuality | weak, drifts (finding 3) | carried by state; measurable by state-swap | state plus weights; unknown whether adapters add distinctness — persona fine-tuning narrowed a population in one study (Xiao et al. 2026) | strongest in principle | as IB-2 |
| Interpretability | poor | high: every decision cites state | adapter is opaque | poor | highest |
| Learning | none that persists | non-parametric: memories, procedures, utilities (finding 4) | adds parametric learning | genuine but slow and low-ceiling: 10–100M-word models reach grammatical competence only (Warstadt et al. 2023; Hu et al. 2024) | chunking and RL exist; no language learning |
| Catastrophic forgetting | n/a | none at the weight level; store growth and stale items instead | real risk under sequential training | real risk | none at the weight level |
| Reliability | hallucination unchecked | controller validates proposals | as IB-2 | weak | high within authored knowledge |
| Maintenance | trivial | moderate: controller rules are hand-built | high: adapters are tied to one base model (issue C-11) | very high | high: knowledge engineering; pyactr is GPL-3.0 |

**Assessment.**

- IB-1 fails the requirement by definition and by evidence.
- IB-4 honours the vision most literally and is infeasible as a route to useful capability on CPU. I recommend recording it as *Deferred* research (a tiny personal model for one narrow function), not rejecting it.
- IB-5 has the right structure and the wrong economics: forty years of evidence that hand-authored knowledge does not scale. Its structure should be borrowed, not its runtime.
- IB-2 is supported by findings 1, 2, 4 and 6.
- IB-3 is the only option that gives each individual private *neural* parameters, which is closest to the founder's phrase "small individual brain". Its costs are concrete: training time, loss of batching, opacity, and breakage when the Shared Brain's base model changes. Whether it adds anything over IB-2 is an empirical question.

### 3.2 Shared Brain

| Option | Description | Assessment |
|---|---|---|
| **SB-1** One general model plus governed stores | One local model, embedding model, capability registry, knowledge store, behind a gateway. | Simplest thing that satisfies INV-002 and CPU-M-003. One model is a single point of failure and a single source of bias and style (issue C-13). |
| **SB-2** Routed specialists | Several models or modules behind one gateway and one version. | Each extra model costs 2.5–5 GB of memory and its own evaluation. Non-neural specialists (planner, validators, calculators) are nearly free and are where finding 2 says the reliability is. |
| **SB-3** Knowledge only | Shared knowledge and skills; each individual runs its own model. | Contradicts CPU-M-003 and IBR-008 at any useful model size. |
| **SB-4** External cloud model | A hosted model behind the gateway. | Contradicts DATA-009 and NFR-009 for the core. Could be allowed for offline research and curriculum authoring if the founder decides so (founder decision MD-05). |

### 3.3 Recommendation

**Individual brain: IB-2 for Phase 1, with IB-3 run as a controlled experiment in Phase 2 (experiment E-04) before any decision to adopt it.**
**Shared Brain: SB-1, with the capability registry designed so that SB-2 specialists — non-neural first — are added behind the same gateway and version.**

This combines all three approaches named in master §5.2, as the master document anticipates.

What this design gives up, stated plainly: under IB-2 nearly all language-level reasoning runs in the shared model. The individual brain is control, memory, motivation and learned state. The founder has accepted this for the first prototype (D1), on condition that each individual has a genuine independent cognitive controller with the six properties listed in that decision, and that individual-specific trainable components are investigated in Phase 2.

---

## 4. Proposed design

### 4.1 Allocation of functions (answers open questions 4, 17, 18)

| Function | Where | Mechanism |
|---|---|---|
| Identity, goals, plan state, working memory | individual brain | typed records |
| Attention and prioritization | individual brain | scored candidate list; scores are logged and recomputable |
| Need, affect and trait updates | individual brain | documented rules over bounded variables |
| Memory encoding, retrieval ranking, forgetting | individual brain | typed store; activation-based retention in the style of ACT-R's base-level equation combined with relevance |
| Confidence | individual brain | computed from evidence count, source reliability and agreement — not the model's stated confidence, which is poorly calibrated (Xiong et al. 2024) |
| Reactive behaviour | individual brain | condition–action procedures with learned utilities; no model call |
| Permission, precondition and source checks | individual brain and policy engine | deterministic |
| Plan structure and validation | individual brain | structured plans checked against action schemas |
| Plan and decomposition proposals | Shared Brain | model output constrained to a schema, treated as a proposal |
| Language understanding and generation | Shared Brain | model |
| Commonsense and general knowledge | Shared Brain | model, plus the validated knowledge store |
| Summarization for consolidation | Shared Brain | model, with links to source records kept by the individual |
| Embeddings | Shared Brain | small embedding model |
| Curricula, assessments, validators, shared skills | Shared Brain | versioned registry |
| World state, time, body physics | simulator | authoritative, outside both brains |

### 4.2 Decision cycle

One cycle per entity per simulation step:

1. **Perceive** — receive typed percepts from the body interface (a stub until Phase 4).
2. **Regulate** — update need, affect and fatigue variables by rule.
3. **Retrieve** — rank memories by activation and relevance to current goals and percepts.
4. **Attend** — score candidate concerns; pick the focus.
5. **Decide** — if a learned procedure matches with enough utility, act reactively. Otherwise deliberate: assemble context from state, call the Shared Brain, and receive a schema-constrained proposal.
6. **Validate** — check the proposal against permissions, action preconditions and source records. Reject or repair.
7. **Act** — submit the action to the simulator or send a message.
8. **Record** — write the episode with provenance and both timestamps.
9. **Learn** — update activations and utilities; queue items for consolidation.

Step 5's reactive branch is what satisfies COG-001 and the degraded mode of IBR-012: with the Shared Brain down, an individual still perceives, regulates, retrieves, acts on known procedures and records. It cannot converse freely or solve novel problems, and it says so from a local template.

A **salience gate** decides when deliberation is allowed: novelty, a failed expectation, a goal conflict, being addressed by someone, or a scheduled reflection. This gate is the main control on CPU load (finding 6).

### 4.3 What "learning" means here

Learning is a durable change in an individual's persisted state, caused by its own recorded experience, that raises its score on held-out tasks with the Shared Brain version fixed, survives a restart, and disappears when the learned artefacts are removed (AT-LRN-01). Four mechanisms, in order of adoption:

1. **Semantic consolidation** — episodes are abstracted into knowledge records that keep links to their sources.
2. **Procedure acquisition** — a method that succeeded is stored as a verified procedure with preconditions and a utility that rises and falls with outcomes.
3. **Exemplar memory** — solved cases are retrieved for similar problems.
4. **Parametric adaptation** — optional, IB-3, pending experiment E-04.

Mechanisms 1–3 reach the model as retrieved context. The founder's definition (D2, ADR-0005) accepts this as learning only when the change is durable, caused by the individual's own experience, shown on held-out items against a baseline, and reduced when the learned state is removed. Repeating a stored answer is retrieval, not learning: only gains on novel-application items count (AT-LRN-09).

### 4.4 Storage and isolation

Proposed, to be confirmed in ADR-0003 after a spike:

- **One database file per individual**, typed tables per memory class, with full-text and embedding search. The file is the isolation boundary: an individual's process opens only its own file, and export, backup and snapshot are file operations.
- **Shared knowledge** in a separate store with its own schema, which cannot hold episode or belief records.
- **Audit and event log** append-only and separate, with a hash chain.
- **Model weights and configuration** separate again (DATA-003).

Alternatives considered: a server database with row-level security (stronger tooling, weaker isolation-by-construction, an extra service to run offline); a versioned database with native branching (attractive for timelines, heavier, to be evaluated against event-log replay in E-12). An embedded graph database was considered and set aside because its main project was archived in 2025.

Side channels through the shared runtime — prompt caches, saved slot files, logs, embedding indexes — are a named risk (issue G-06) with a dedicated test (AT-SB-04).

### 4.5 Time and reproducibility

- All state changes are events in an append-only log carrying simulation time, wall-clock time and timeline ID. A checkpoint is a consistent snapshot of every store plus the Shared Brain knowledge-version pointer.
- **Replay** re-applies recorded events, including recorded model outputs, and is exact.
- **Re-execution** calls the model again and is not exact: the runtime's own documentation says results are not guaranteed identical across batch sizes or with prompt caching. Branching a timeline is re-execution from a snapshot and is expected to diverge.
- Everything outside the model — controller, memory, simulator, inheritance — is deterministic under a recorded seed.

How branches relate to "one" Shared Brain is issue C-04.

---

## 5. CPU design

Details and measurements are in `docs/CPU_BENCHMARK_PLAN.md`. The design choices that follow from CPU-first:

1. **One model server process, weights loaded once**, serving all individuals through request slots. No per-individual copy (CPU-M-003).
2. **Schema-constrained output** on every deliberative call, so the controller parses a structure rather than prose and small-model formatting errors are impossible by construction.
3. **Prompt layout for cache reuse**: the stable shared prefix first, the individual's context after it.
4. **Short calls**: a decision is tens of output tokens, not an essay. Long generation is reserved for work products.
5. **Salience-gated deliberation** (§4.2).
6. **Training is offline**, never in the runtime loop (master §18.1).
7. **A small embedding model** on CPU for retrieval.

Published figures bracket a 4-billion-parameter model at 4-bit quantization at roughly 15–35 tokens per second for generation on 16-plus-core machines, which works out to an estimated 3–12 deliberative calls per minute in total. On that estimate, each individual can deliberate every 10–40 seconds at a population of 2, every 1–3 minutes at 10, and every 10–35 minutes at 100. These are estimates derived from other people's hardware, not measurements; no data was found on how throughput scales with parallel slots on CPU. The first approved experiment (E-01) replaces them with measurements.

---

## 6. Comparison arms

Open question 19 asks whether the design beats a conventional independent-agent baseline. The literature gives reason for humility: multi-agent systems show 41–87% failure rates across frameworks, independent agents amplify errors about 17-fold, and a single agent matches or beats multi-agent setups at equal token budgets on reasoning tasks (Cemri et al. 2025; Kim et al. 2025; Tran & Kiela 2026). The architecture must therefore be justified on persistence, individuality, isolation and learning — not on raw task accuracy. Every gate reports these arms:

| Arm | Definition | Required |
|---|---|---|
| **A** | The base shared model with a simple task prompt | yes (FD-002) |
| **B** | The same model with persona and context prompting, and a private vector store | yes (FD-002) |
| **C** | The same model behind the persistent individual cognitive controller with typed private state and memory — the proposed system | yes (FD-002) |
| **D** | Arm B given its full interaction history in context | additional; kept because full-context baselines beat structured memory in published benchmarks |

Controlled conditions for every comparison: the same model version, task set, tool budget and compute conditions across arms; hidden held-out tasks; scoring by a deterministic checker or an independent judge. (Founder decision FD-002.)

Results report variance across individuals, not only means.

---

## 7. Fidelity tiers for human-inspired capabilities

Master §8 requires a defined simulation fidelity level for each capability. Proposed scale:

| Tier | Meaning |
|---|---|
| T0 | Not represented |
| T1 | Recorded attribute with no dynamics |
| T2 | Rule-based dynamic variable with documented update rule |
| T3 | Adaptive: changes with the individual's experience and is measured |
| T4 | Validated against human data for a stated task |

No capability is planned at T4 in any phase; reaching it would need human comparison data and independent review.

| Domain | MVP (Gates 1–3) | Gate 4–5 target | Notes |
|---|---|---|---|
| Identity, goals, planning, attention | T3 | T3 | core of the individual brain |
| Episodic, semantic, procedural, source, prospective memory | T3 | T3 | |
| Autobiographical, social memory | T1 | T3 | |
| Spatial memory, sensory traces | T0 | T2 | need a world |
| Working memory | T2 | T2 | capacity is a parameter |
| Language | shared model as-is | T3 for proficiency tracking | issue C-01 |
| Personality traits | T2 | T3 | bounded change with history |
| Needs: energy, fatigue | T2 if the "should have" is taken | T2 | |
| Other needs (10) | T0 | T2 | parallel weights, no fixed hierarchy |
| Affect (valence, arousal, appraisal) | T0, or T2 if the "should have" is taken | T2 | |
| Vision, hearing | T0 | T2 as typed symbolic percepts | pixel and audio perception stays optional (issue C-12) |
| Touch, proprioception, vestibular, interoception, nociception, thermosensation | T0 | T2 | |
| Taste, smell | T0 | T1–T2 | |
| Physiology: energy/metabolic, sleep/circadian | T0 | T2 | |
| Physiology: other organ systems (12) | T0 | T1, T2 only where an ablation shows a behavioural effect | R-007 |
| Development stages | T0 | T2 | per-capability gating, not global stages |
| Social relationships, trust | T1 | T3 | |
| Theory-of-mind-like inference | T0 | T2 with stored uncertainty | weak in small models |
| Culture | T0 | T2 (configuration packages) | |
| Creativity | shared model as-is | T2 (attribution and rubrics) | |
| Inheritance | T0 | T2 at Gate 6 | |
| Economy, world events | T0 | T2 at Gate 7 | |

---

## 8. Decisions to record as ADRs

| ADR | Subject | Depends on |
|---|---|---|
| ADR-0001 | Brain boundaries and operational definitions — **Approved 2026-11-30** (D1, D4) | — |
| ADR-0002 | Shared Brain model and runtime — not written; waits for the complete benchmark | founder (FD-012) |
| ADR-0003 | Memory store and timeline mechanism | E-05, E-12 |
| ADR-0004 | Individual learning mechanism (IB-2 only, or IB-3) | E-04 |
| ADR-0005 | Definition of learning; development with a pretrained model — **Approved 2026-11-30** (D2, D3) | — |
| ADR-0006 | Timeline branches and the Shared Brain — **Approved 2026-11-30** (FD-007) | — |
| ADR-0007 | Forgetting, deletion and audit — **Approved 2026-11-30** (FD-006) | — |
| ADR-0008 | Tool sandbox | before any entity receives a tool |
