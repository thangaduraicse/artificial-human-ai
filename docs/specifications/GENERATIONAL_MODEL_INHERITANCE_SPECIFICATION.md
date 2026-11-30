# Generational Model Inheritance Specification

**Document ID:** AHAP-GMI-001 · **Version:** 0.1 · **Date:** 2026-11-30
**Status: NOT STARTED — RESEARCH PENDING.** A draft framework written from the founder's directive: invariants, channels and lifecycle that any future research must respect. It contains no research finding and recommends no inheritance mechanism. The GMI identifiers are **draft candidate requirements**, not requirements; they would enter the master document only through a founder-approved change proposal after research. Nothing here is built, trained or merged.
**Architecture:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Authority:** founder directive "Generational Artificial Model Inheritance" (decision-log entry GI-1); builds on founder decision FD-010 and requirements GEN-001 … GEN-010, DNA-001 … DNA-007, DNAF-001 … DNAF-010.
**Research programme:** `research/programs/generational-model-inheritance/README.md`.

---

## 1. The objective

> **Model A + Model B → Model C.** Investigate whether two parent AI individuals can contribute inherited characteristics, learned capabilities and compatible cognitive components to a new AI individual that has its own independently developing brain.

This is inspired by human inheritance and generational development. It is not a replication of human reproduction or of biological genetics, and no document or interface may say that it is.

**What "Model" means here.** A, B and C are AI individuals. Under the approved architecture (ADR-0001) an individual's brain is its persistent state, private typed memory, goals, learning state and controller; all individuals think with one shared language model. An individual has neural parameters of its own only if the Phase 2 experiment on individual-specific trainable components (E-04) leads the founder to adopt them. This specification therefore separates what can be inherited today, through state, from what could be inherited only if individuals come to own trainable components.

## 2. Invariants

| ID | Invariant |
|---|---|
| GMI-001 | Every generation event creates a new individual with a new immutable identity, a new individual brain, a new memory namespace and a new developmental history. |
| GMI-002 | There is exactly one logical Shared Brain, common to A, B, C and every other individual. No parent and no child is ever merged into it, and a generation event changes neither its model weights nor its shared knowledge. |
| GMI-003 | Parents' private episodic memories and personal experiences are never inherited. They are excluded by default at extraction, and their absence in the child is verified by test. |
| GMI-004 | A generation event requires explicit administrator authorization, recorded before any step runs. |
| GMI-005 | In the child, inherited characteristics, inherited neural components, acquired knowledge and personal experience are stored and labelled as distinct origins and are never merged. |
| GMI-006 | The child is not a copy of either parent. Its individual state is not identical to a parent's, and it develops through its own experience. |
| GMI-007 | No claim is made that human reproduction, biological inheritance or human genetics has been replicated. Every biological term used has a row in `docs/specifications/TERM_REGISTRY.md`. |
| GMI-008 | Seven channels are kept distinct in design, storage and evaluation: (1) genetic-analogue inheritance, (2) regulation, (3) developmental influence, (4) cultural transmission, (5) learned knowledge, (6) neural parameter inheritance, (7) procedural capability inheritance. |

## 3. Seven channels, kept apart

The founder's directive requires that biological DNA and artificial model parameters are not treated as equivalent. What each channel is in human biology is for the research programme to establish from verified sources; this table fixes only how the platform keeps them apart.

| # | Channel | Computational counterpart here | Passed to C by default? |
|---|---|---|---|
| 1 | Genetic inheritance | The **inheritance schema**: a versioned record of inherited factors, recombined under a seed (§4) | Yes, by rule |
| 2 | Epigenetic regulation | A **regulation layer**: how strongly inherited factors are expressed, set during C's own development (§4.4) | No |
| 3 | Developmental influence | C's **developmental environment** and its own experience (§7 Stage 5) | Not inherited — experienced |
| 4 | Cultural transmission | **Validated shared knowledge** in the Shared Brain, and **parent-derived curricula** (§6) | Through teaching and the Shared Brain, not through the schema |
| 5 | Learned knowledge | A parent's acquired knowledge | No |
| 6 | Neural parameter inheritance | Combination of **individual-scoped trainable components** (§5) | Only if such components exist, and only by a mechanism that has passed its experiment |
| 7 | Procedural capability inheritance | Transfer of **validated procedures**, re-validated in the child (§6) | Yes, by rule, marked unverified until C is assessed |

## 4. System A — artificial genetic inheritance

| ID | Requirement |
|---|---|
| GMI-010 | The inheritance schema is versioned and typed (extending DNA-001) and covers: foundational traits, developmental parameters, individual predispositions, learning tendencies and selected behavioural parameters. |
| GMI-011 | Representation is multi-factor: each expressed characteristic is computed from many small inherited contributions plus an environmental term. No single field determines a characteristic. |
| GMI-012 | Recombination is deterministic under a recorded seed, inspectable, and records for every factor which parent it came from. |
| GMI-013 | Variation and mutation stay within approved bounds; the rate and distribution used are recorded with the event. |
| GMI-014 | A regulation layer may modulate how strongly inherited factors are expressed in response to the individual's developmental environment. Regulation records belong to the individual and are not inherited by default. |
| GMI-015 | No factor encodes group superiority, and nothing is inferred from sex, gender, caste, religion, ethnicity or other sensitive attributes (extends DNA-007). |
| GMI-016 | The schema contains no secrets, credentials, memories, instructions or executable code. |
| GMI-017 | Validated skill inheritance: only a skill with assessment evidence in the parent is eligible. The child receives it as an inherited capability marked unverified, and holds no proficiency level until the child itself is assessed. |

### 4.1 What the schema holds

| Group | Examples of factors | Affects |
|---|---|---|
| Foundational traits | trait priors that bias the controller | attention weighting, risk tolerance, persistence |
| Developmental parameters | pacing of per-capability gating | when capabilities may be unlocked |
| Individual predispositions | initial need weights | motivation |
| Learning tendencies | exploration rate, practice spacing, retention parameters | how the individual learns |
| Behavioural parameters | communication style parameters | expression |
| Capability references | identifiers of validated procedures and curricula (channel 7), never their content | what C may be taught first |

### 4.2 Recombination

The recombination ruleset is an open research question. Candidate rulesets will be versioned and compared experimentally; none is chosen here.

### 4.3 What the schema must not be

It is not a store of the parents' knowledge, not a copy of their memories, not a prompt, and not a description of their personalities in words. It is numbers with bounds and provenance.

### 4.4 Regulation

Regulation is where environment meets inheritance: the same inherited factors may be expressed differently in individuals raised differently. Whether regulation should ever be passed on is an open research question; until research says otherwise it is not.

## 5. System B — neural model inheritance

| ID | Requirement |
|---|---|
| GMI-020 | Neural inheritance applies only to individual-scoped trainable components. The Shared Brain's base weights are never an input to, or an output of, a generation event. |
| GMI-021 | Before any neural recombination a compatibility check compares architecture, parameter shapes, tokenizer, base-model hash and recorded training history of the parental components. A mismatch stops the event. |
| GMI-022 | Each neural inheritance method is a separately versioned and separately evaluated mechanism. None is adopted on theoretical feasibility; adoption needs an experiment and an ADR. |
| GMI-023 | Competing methods are maintained side by side, and the independently initialized baseline (arm A) is run in every comparison. |
| GMI-024 | A generation event reads the parents' components and never modifies them. |
| GMI-025 | Every neural or distillation mechanism is tested for leakage of parents' private memories into the child before it may be used. |
| GMI-026 | A distillation transfer set contains no private episodic content of either parent, and its provenance is recorded. |
| GMI-027 | It is never assumed that the child is better than, or as good as, either parent. The child is evaluated and losses are recorded. |
| GMI-028 | Each method declares its compute and memory budget, which is measured on the reference hardware before the method is used beyond an experiment. |

### 5.1 The twelve approaches the founder asked to be investigated

No comparison of these approaches has been made. The questions to be asked of each are in `research/programs/generational-model-inheritance/RESEARCH_QUESTIONS.md`. This table records only where each would attach in the approved architecture; it does not rank or recommend any of them:

| # | Approach | Attaches to | Needs individuals to own trainable components? |
|---|---|---|---|
| 1 | Model weight inheritance | individual-scoped component | yes |
| 2 | Compatible neural parameter recombination | individual-scoped component | yes |
| 3 | Model merging and weight interpolation | individual-scoped component | yes |
| 4 | Adapter and LoRA inheritance | individual adapter on the shared base | yes |
| 5 | Adapter merging and compatibility | individual adapter on the shared base | yes |
| 6 | Teacher–student distillation from both parents | new child component trained on parents' outputs | yes for the child; parents may be state-only |
| 7 | Modular neural component inheritance | individual module set | yes |
| 8 | Evolutionary neural architecture search | structure of the individual component | yes |
| 9 | Neuroevolution and controlled mutation | individual component or its hyperparameters | yes for weights; no for hyperparameters in the schema |
| 10 | Transfer learning and meta-learning | learning tendencies in the schema; or an initialization | no for schema-level tendencies |
| 11 | Knowledge and procedural skill transfer | validated procedures and curricula (channel 7) | **no** |
| 12 | New-model initialization from parent capabilities | initialization of the child component | yes |

### 5.2 What is not permitted

- Merging A and B into the Shared Brain, or deriving C from the Shared Brain's weights alone and calling that inheritance.
- Combining components with different architectures, shapes, tokenizers or bases by weight arithmetic.
- Giving C a parent's component unchanged and calling C a new individual (GMI-006).
- Any training, merging or model construction before the founder approves the relevant experiment stage (GMI-046).

## 6. Cultural and procedural transmission

These channels work with the architecture as approved today, because they move validated, non-neural artefacts.

- **Parent-derived curricula.** A curriculum built from what a parent demonstrably learned, authored and verified under the offline-authoring controls, and taught to C through C's own learning activities. What C acquires is C's acquired knowledge.
- **Procedural capability transfer.** A validated procedure from a parent's learning state may be offered to C. In C it is an inherited capability marked unverified, cannot fire reactively until it has succeeded for C, and counts toward no skill level until C is assessed (GMI-017).
- **The Shared Brain.** Knowledge a parent contributed and the pipeline validated is available to C exactly as to anyone else. This is cultural transmission, not inheritance, and it is not specific to C.

GMI-039: no individual may place private memories or unverified beliefs into its own inheritance profile, into another individual's, or into the Shared Brain. Only assessed, validated items are eligible, and each passes the same checks as a shared-knowledge contribution.

## 7. The generational lifecycle

| ID | Requirement |
|---|---|
| GMI-030 | **Stage 1, parent selection** records: both parent identities; each parent's individual-brain version (state hash and schema version); the Shared Brain release; each parent's inheritance profile; eligible capabilities; approved inheritance permissions; the authorizing administrator. |
| GMI-031 | **Stage 2, inheritance extraction** produces an extraction manifest listing every item taken from each parent, by channel. Private episodic memory is excluded by default and the manifest shows the exclusion. |
| GMI-032 | **Stage 3, recombination** records, per channel, the mechanism, its version, the ruleset and the seed. Channels are not forced into one mechanism. |
| GMI-033 | **Stage 4, creation** gives C: a new unique identity; a new individual brain; a new memory namespace; a new developmental history; the selected inherited characteristics; the approved inherited capabilities; parent lineage references; and no memory records of personal experience. |
| GMI-034 | **Stage 5, independent development**: C's learning writes only to C's own state. There is no continuing synchronization of state or parameters between C and its parents. |
| GMI-035 | **Stage 6, evaluation** measures, against A, against B and against an independently initialized baseline, which parental capabilities C retained, combined, improved or lost. |
| GMI-036 | **Stage 7, continuity** stores a lineage record and a reproducibility package (inputs, versions, seeds, manifests). Each later generation needs its own authorization, and a maximum generation depth is a configured limit. |
| GMI-037 | Population and compute quotas are checked before Stage 4 and reserved for the child. |
| GMI-038 | A failed or abandoned generation event is recorded with its reason. A child can be archived. |
| GMI-039 | Eligibility rule for inheritance profiles and the Shared Brain, as stated in §6. |

```text
 administrator authorization (GMI-004)
        │
 1 parent selection ──► record (GMI-030)
        │
 2 extraction ──► manifest; episodic memory excluded (GMI-031, GMI-003)
        │
 3 recombination ──► schema recombined under seed (System A)
        │            compatible components combined, only if they exist (System B)
        │            procedures and curricula selected (channels 4 and 7)
        │
 4 creation ──► new identity, brain, namespace, history; lineage references (GMI-033)
        │        quota reserved (GMI-037)
        │
 5 independent development ──► C learns through its own experience (GMI-034)
        │
 6 evaluation ──► retained / combined / improved / lost, against A, B and baseline (GMI-035)
        │
 7 continuity ──► lineage record, reproducibility package (GMI-036)

 The Shared Brain is the same for A, B and C throughout and is never an input to recombination.
```

## 8. Data

Records that would be needed, to be added to `docs/DATA_AND_MEMORY_MODEL.md` only when the programme is authorized:

| Record | Store | Content |
|---|---|---|
| Inheritance profile | lineage and genotype registry | an individual's schema values with per-factor provenance |
| Generation event | lineage and genotype registry; audit log | the Stage 1 record, authorization, ruleset versions, seeds |
| Extraction manifest | lineage and genotype registry | every item taken, by channel and parent |
| Neural artefact record | model assets, individual scope | component hash, base-model hash, shapes, training-history reference — only if such components exist |
| Evaluation record | evaluation store | Stage 6 results, including losses |

Every item C receives carries origin *inherited capability* and the generation event that supplied it.

## 9. Evaluation and integrity

| ID | Requirement |
|---|---|
| GMI-040 | Inheritance methods are compared through the six experimental arms A–F, each specified with hypothesis, parents, initial conditions, mechanism, data, CPU and RAM, training, evaluation set, baseline, reproducibility settings, failure conditions and expected output. |
| GMI-041 | Success is judged on capability and behaviour. It never rests solely on weight similarity or on token speed. |
| GMI-042 | Diversity is measured across generations, with detection of convergence and of loss of variation. |
| GMI-043 | Unsuccessful experiments are recorded with the same completeness as successful ones. |
| GMI-044 | Three kinds of statement are kept separate everywhere: published evidence, the project's own experimental observations, and speculative hypotheses. |
| GMI-045 | Whoever implements an inheritance experiment does not review or certify its results. |
| GMI-046 | No generational engine is built, no model is trained and no weights are merged before the founder approves the experiment stage concerned. |

No acceptance test exists yet for this programme. The measurement areas and the experimental arms are templated in `research/programs/generational-model-inheritance/ACCEPTANCE_CRITERIA_TEMPLATE.md` and `research/programs/generational-model-inheritance/EXPERIMENT_MATRIX_TEMPLATE.md`.

## 10. Safety

- Generation is a privileged action: administrator only, quota-bound, audited (`docs/SECURITY_AND_SAFETY.md` §5.4).
- No individual can initiate, copy or parameterize a generation event.
- A child's creation counts against the population cap; the cap and the generation-depth limit are platform-plane controls that no timeline restore can undo.
- Evolutionary search over populations is the technique family with the clearest route to uncontrolled growth; any experiment using it runs with a fixed population, a fixed generation count and no self-directed creation.
- The entity-treatment policy applies to children as to any individual.

## 11. Dependencies and order

| This needs | Because |
|---|---|
| Gate 2 (measurable learning) | "Capability a parent has" must be measurable before retention in a child can be |
| The outcome of experiment E-04 | System B exists only if individuals own trainable components |
| The CPU baseline and model decision | Compute budgets for arms C, D and F cannot be stated without them |
| A founder-approved change proposal | These are draft candidate requirements until then |
| Phase 6 and Gate 6 | Generational creation remains a later gated feature (FD-010) |

## 12. What is not known

Whether any neural inheritance method yields a child that retains two parents' capabilities; whether inherited procedures help a different individual; whether an inheritance schema produces measurable, stable differences between children; what any of it costs on CPU; and how diversity behaves over generations in a small managed population. These are the questions the research programme exists to answer; see `research/programs/generational-model-inheritance/OPEN_QUESTIONS.md`.
