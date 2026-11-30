# Phase 0 Architect Review

**Document ID:** AHAP-REVIEW-001 · **Version:** 0.1 · **Date:** 2026-11-30
**Reviewed:** `docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md` v0.1, all 31 sections
**Author:** Claude Code, acting as research architect. This review has **not** been independently reviewed, which master §4.3 and Gate 0 require.
**Status:** Reviewed by the founder on 2026-11-30; decisions D1–D8 are recorded in `docs/decisions/DECISION_LOG.md` and their effects are summarized in §10. Sections 1–9 are kept as originally written, as the record of what the founder decided on. No product implementation code has been written. No requirement has been removed, reworded or weakened.
**Architecture (D4):** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.

Companion documents: `docs/ARCHITECTURE_OVERVIEW.md`, `docs/decisions/ADR-0001-two-brain-boundaries.md`, `docs/CPU_BENCHMARK_PLAN.md`, `docs/REQUIREMENTS_TRACEABILITY.md`, `requirements/acceptance-tests/ACCEPTANCE_TESTS.md`, `docs/RISKS_AND_DEPENDENCIES.md`, `docs/ROADMAP.md`, `docs/RESEARCH_REGISTER.md`. Sources are cited by author and year; the register records each one and how far it was checked. Most were verified at abstract or metadata level, not read in full.

---

## 1. Verdict

**The vision can be preserved. The first milestone is achievable. Several requirements cannot be met as literally written, and three of them go to the heart of the design.**

1. **The two-brain architecture is buildable on CPU for a small population**, as a per-individual cognitive controller with private typed memory in front of one shared local language model. The pieces are each supported by evidence. The combination, running on a local CPU model, has no published precedent; it is this project's own experiment.

2. **The deepest problem is that a pretrained shared model already knows what individuals are supposed to learn.** An "infant" that thinks with a model trained on adult text is role-playing. An individual that "learns React" through a model that already knows React has not learned it. Development, language acquisition and skill acquisition all need a definition that survives this (C-01), and the founder must choose it.

3. **Under the recommended design, all individuals think their language-level thoughts with the same model.** Each individual's distinctness lives in its state, memory, goals and learned procedures. Whether that is an acceptable meaning of "small individual brain" is the founder's decision (ADR-0001). The alternative — private neural parameters per individual — is possible but costly on CPU and its benefit is unproven.

4. **One shared model pulls individuals toward sameness.** This is documented, it worsens when agents interact, and it will not be fixed by personality settings. Individuality must be proved by behaviour tests at every gate.

5. **Small CPU models cannot do several things the specification asks of cognition**: reliable planning, robust reasoning about other minds, calibrated self-knowledge, professional-quality work. These must be carried by deterministic components or scoped down.

6. **The human-science assumptions are mostly careful.** The master document already hedges where the evidence is weak. The main corrections are to inheritance, life stages, emotion recognition and the strength of early-experience effects (§2, §5).

7. **CPU feasibility is unmeasured.** The only machine available has two physical cores. Estimates from other people's hardware suggest a handful of deliberative model calls per minute in total. Nothing numeric should be promised before the baseline is run.

8. **All 14 references in the master evidence library exist.** Two need fuller citations and one site could not be reached.

---

## 2. Validation of the vision against current research

Verdicts: **Sound** — consistent with the evidence located. **Sound with changes** — keep, with the stated correction. **Contested** — the science is unsettled; treat as a hypothesis. **Not reviewed** — I did not research it in this pass.

| Master area | Verdict | Evidence in brief | What to change or keep |
|---|---|---|---|
| Individual brain + Shared Brain (§2, §5–§7) | Sound with changes; unprecedented on CPU | Controllers that filter model output outperform the model alone (Kirk et al. 2023). Persona prompts drift (Li et al. 2024; Luz de Araujo et al. 2025). Shared-model populations homogenize (Wang et al. 2025; Xiao et al. 2026). Every population study located used cloud models. | Adopt operational definitions (ADR-0001). Prove individuality behaviourally. Compare against four baselines. |
| Perception (§8.1) | Sound with changes | Sensing through a body and viewpoint is ordinary simulation practice. | Use typed symbolic percepts. Pixel and audio perception stays optional (C-12). |
| Body and physiology (§8.2–§8.3) | Contested | Hunger, fatigue and illness affecting motivation is established. Interoceptive inference is a theoretical framework (Seth 2013; Barrett & Simmons 2015). Showcase embodiment effects are small or failed replication (Wagenmakers et al. 2016; Coles et al. 2022). The standard interoception measure is disputed. | Start with energy and fatigue. Add a variable only when an ablation shows it changes behaviour (U-02). The master's PHY-008 stance is right. |
| Needs (§8.4) | Sound | Needs predict well-being across 123 countries, but no fixed ordering holds (Tay & Diener 2011). The master imposes no hierarchy. | Parallel needs with context-dependent weights. Homeostatic reward (Keramati & Gutkin 2014) is a usable hypothesis, not established human mechanism. |
| Affect (§8.5) | Sound with changes | Valence and arousal are a defensible descriptive core (Russell 1980). No reliable facial or physiological signature per emotion category (Barrett et al. 2019; Siegel et al. 2018). | Discrete emotions are labels, not natural kinds. "Emotion recognition" must be uncertain, context-based inference — AFF-003 already says so. |
| Cognition (§8.6) | Sound with changes | Fast-versus-deliberative is contested as psychology (Melnikoff & Bargh 2018) and useful as engineering. Small models fail planning, theory-of-mind transfer and calibration (Valmeekam et al. 2024; Sarangi & Salam 2025; Xiong et al. 2024). | Keep COG-001 as an architecture pattern only. Plans validated symbolically. Confidence computed by the controller. |
| Language (§8.7) | **Not achievable as written** | Models trained on child-scale input reach grammatical competence only (Warstadt et al. 2023). A pretrained model has nothing left to acquire. No small model located names Tamil. | See C-01, C-17. Track proficiency by test; measure Tamil before scheduling it. |
| Personality (§8.8) | Sound with changes | Five-factor measures fail outside Western, educated samples (Laajaj et al. 2019). Stability rises with age and is never complete (Roberts & DelVecchio 2000; Bleidorn et al. 2022), which supports IDN-003. Questionnaires are invalid for language models (Sühr et al. 2023; Han et al. 2025). | Choose a small trait set as an engineering model and say so. Test traits by behaviour, never by self-report. |
| Creativity (§8.9) | Not reviewed | — | Research before Phase 5. |
| Development (§9) | Sound with changes | Domain-general stages are contested; abilities peak anywhere from the teens to after 40 (Hartshorne & Germine 2015). Attachment effects are small and not stable past 15 years (Fearon et al. 2010; Pinquart et al. 2013). Responsive caregiving improves early outcomes modestly in 102 trials (Jeong et al. 2021). Attachment theory's dyadic model is culturally narrow (Keller 2018). | Gate capabilities one by one, not by global stage. Keep early-experience effects small and probabilistic — DEV-005 is right; enforce it numerically. "Serve and return" as a specific mechanism remains a hypothesis. |
| Memory (§10) | Sound with changes | Human memory is reconstructive and source is inferred at recall (Schacter 1999; Johnson et al. 1993). The episodic/semantic split is useful, not sharp (Renoult et al. 2019). Human reconsolidation effects failed replication (Hardwicke et al. 2016). Sleep benefit is moderate and task-dependent (Berres & Erdfelder 2021; Cordi & Rasch 2021). Working-memory capacity holds only under boundary conditions (Cowan 2001). | Stored provenance is a deliberate improvement on human memory, not a model of it — say so. Do not build a reconsolidation feature. Justify consolidation computationally. Make working-memory capacity a parameter. No study evaluates all twelve memory classes. |
| Learning (§11) | Sound with changes | Held-out, transfer and retention testing is good practice. Learning from stored experience shows out-of-distribution gains (Wang et al. 2024; Zhou et al. 2025) but stored errors propagate (Xiong et al. 2025). | Define learning (C-02). Gate what gets stored. |
| Social (§12) | Sound with changes | Context-specific trust matches the dominant framework (Mayer et al. 1995). Theory of mind is not one construct (Quesque & Rossetti 2020). Multi-agent language-model systems often lose to one agent at equal compute (Kim et al. 2025; Tran & Kiela 2026). | Do not expect group intelligence by default (U-12). Measure it. |
| Culture (§13) | Sound with changes | Culture as a transmitted, evolving system is established (Boyd et al. 2011). Fixed culture score vectors are contested (McSweeney 2002). Language models flatten identity groups (Wang et al. 2025). | Packages are human-sourced and human-reviewed. A model is not a cultural source (G-09). |
| Sex and gender (§14.1) | Sound | Most measured differences are small (Zell et al. 2015). Vocational interests show a large group-level difference whose causes are disputed (Su et al. 2009). | Word the rule as "no deterministic or default assignment from sex or gender", which is exactly true, rather than implying no group differences exist. Test for model-carried bias (G-08). |
| Inheritance (§14.2–§14.3) | Sound with changes | Traits are about 40–50% heritable, spread over very many small effects, with little shared-family effect (Polderman et al. 2015; Chabris et al. 2015). Candidate-gene findings did not replicate (Border et al. 2019). In machine evolution, diversity survives only with explicit niches (Mouret & Clune 2015). | Genotype = noisy continuous priors, not a few named trait switches (C-15). Expect inherited traits to explain under half of outcome variance. |
| Economy and world (§15–§16) | Not reviewed in depth | Audits find that "emergent" phenomena in language-model societies often vanish under controls (Zhou et al. 2025; Larooij & Törnberg 2025). | Treat the platform as an artificial-world sandbox. It is not evidence about real human societies. Research before Phase 7. |
| Timeline control (§16.3) | Sound | Engineering. | Resolve C-04 and C-10. |
| Three levels of improvement (§17) | Sound | Sequential weight editing degrades models (Gupta et al. 2024), which supports keeping individual learning out of shared weights. | Keep. |
| CPU-first (§18) | Feasible for small populations; unmeasured | See `docs/CPU_BENCHMARK_PLAN.md`. | Baseline first. |
| Safety (§20) | Sound, with gaps | — | G-04, G-06, G-07, G-12. |
| Consciousness stance (§1.3, INV-009) | Sound | No leading theory survived adversarial testing intact (Cogitate Consortium 2025). The most cited assessment finds no current system conscious (Butlin et al. 2023). | Keep the rule. A workspace-like design is an architecture choice, never evidence of experience. |

---

## 3. Human capabilities the specification does not cover

Checked by searching the master text for each term; a synonym may have been missed. Sources are in `docs/RESEARCH_REGISTER.md` §7, mostly verified at metadata level. None of these belongs in the MVP. I recommend recording them through a change request (CR-003) as *Proposed* candidates, so that the capability map is complete and each gets an explicit decision.

**Cognitive**

| Capability | Why it matters to this platform | Recommendation |
|---|---|---|
| Habit formation and automatization | The mechanism by which practised behaviour stops needing deliberation — directly relevant to the reactive layer and to CPU cost | Add; it is already implicit in the proposed procedure-utility learning |
| Memory distortion, not only forgetting | The master covers imperfect recall and forgetting but not systematic distortion | Add as a decision: simulate it deliberately, or not (C-05) |
| Cognitive biases and bounded rationality | Human-like decision-making is systematically non-optimal; language-model agents are documented as hyper-rational | Add as a research item |
| Confabulation and limited introspective access | People misreport the causes of their own behaviour; bears on IBR-006 and AFF-005 | Add |
| Habituation | Response decline to repeated stimuli; a cheap, useful attention mechanism | Add |
| Time perception | Subjective duration and timing | Candidate |
| Mind-wandering and spontaneous thought | Offline thought when unoccupied; relates to the optional dream simulation | Candidate |
| Inner speech | — | Candidate |
| Sense of agency | Experience of causing one's actions; relates to body ownership, which is listed | Candidate |
| Motor skill learning | Listed only as "movement and coordination" | Candidate for Phase 4 |
| Core number systems, tool use as a cognitive capacity | Mentioned but shallow | Candidate |

**Biological**

| Capability | Why it matters | Recommendation |
|---|---|---|
| Stress physiology and cumulative load | Stress is named without a mechanism | Add at tier T2 if an ablation supports it |
| Sickness behaviour | Immune response is listed but not linked to motivation and mood | Add the link if illness is simulated |
| Pain affect, as distinct from nociception | The master has the protective signal only | Record; handle under the entity-treatment policy (G-07) |
| Puberty and hormonal transitions | Adolescence is described only psychosocially | Candidate |
| Sexuality and pair-bonding | The master covers reproduction as a mechanism and relationships separately; attraction and mate choice are absent | A founder scope decision; if included, non-explicit and governed |
| Gut microbiome | Human causal evidence is weak | Recommend **not** modelling |

**Psychological**

| Capability | Why it matters | Recommendation |
|---|---|---|
| Mental-health variation | Common in human populations; absent | Candidate, with care: never a diagnosis |
| Neurodiversity | The master covers bodily variation and disability, not cognitive variation | Add as variation in cognitive parameters |
| Grief and loss | Follows from simulated death and archival | Candidate for Phase 6 |
| Mortality awareness | — | Candidate |
| Moral emotions (guilt, shame, pride) | Moral reasoning is listed; moral emotion is not | Candidate for Phase 5 |
| Boredom | A driver of exploration | Candidate |
| Loneliness | Social connection is listed as a need; its absence as a state is not | Candidate |
| Willpower as a depletable resource | Multi-lab replications found an effect near zero (Hagger et al. 2016) | Recommend **not** modelling; use fatigue and opportunity cost |

**Social**

| Capability | Why it matters | Recommendation |
|---|---|---|
| Deception and lying | Absent. Central to realistic social behaviour and to safety | Add, as a governed capability with tests |
| Gossip and third-party reputation | Reputation is listed; its transmission is not | Candidate for Phase 3 |
| Prestige versus dominance | Status appears only as a learned motive | Candidate |
| Joint attention and shared intentionality | Foundation of collaboration and teaching | Candidate |
| Cumulative culture | The reason shared knowledge accumulates — the human analogue of the Shared Brain contribution pipeline | Add as a research framing |
| Natural pedagogy | A contested theory | Candidate |

**Developmental**

| Capability | Why it matters | Recommendation |
|---|---|---|
| Non-shared environment | The largest source of human individual differences and the one a simulation most easily omits | Add as a recorded limit and a research item |
| Gene–environment interplay | Should be diffuse and polygenic, not single-factor | Add to the inheritance research |
| Over-imitation, self-recognition | Developmental markers | Candidate |
| Pretend play as a developmental requirement | Evidence that it is causally crucial is weak (Lillard et al. 2013) | Recommend **not** hard-coding as a milestone |

---

## 4. Contradictions and tensions

Each is stated with the requirements involved, why it matters, the options, and my recommendation. All recommendations are proposals.

### C-01 — A pretrained shared model against "learning" and "development"

- **Requirements:** DEV-002, LANG-001, LANG-003, LEARN-003, SKILL-008, ATS-006, ATS-007, ATS-011, life stages (§9.1).
- **Conflict:** Capabilities must arise through development and learning, not labels. But every individual reasons through a model that already holds adult language and professional knowledge. A model cannot reliably pretend not to know something.
- **Options:**
  1. *Headroom learning.* Individuals learn only what the shared model demonstrably cannot do unaided, proven by a baseline check. Honest; limits what can be called learning.
  2. *World-specific learning.* Individuals learn facts, tools, vocabulary and conventions that exist only in the simulated world, which the model cannot know.
  3. *Gated capabilities.* The gateway refuses a capability to an individual without assessment evidence. Enforceable for discrete tools and services; not for knowledge latent in the model.
  4. *Train each individual from scratch.* True to the vision; infeasible on CPU for useful capability.
- **Recommendation:** 1 + 2 + 3 together, and state plainly in product language that development is simulated at the level of an individual's state and access, not at the level of the underlying model. Record 4 as Deferred research.

### C-02 — "Learning, not prompt changes alone" against CPU and shared-weight rules

- **Requirements:** Gate 2, ATS-006, IBR-010, IMP-003, SBR-008, INV-006.
- **Conflict:** The only learning that is not ultimately a change in what the model is shown is a change in weights. Individual weight changes are costly on CPU, forbidden for shared weights, and fragile.
- **Options:** (a) define learning as durable, experience-caused change in individual state that raises held-out scores and vanishes when removed; (b) require per-individual weight updates.
- **Recommendation:** (a), with "prompt changes alone" read as "a developer editing a prompt". Test (b) as experiment E-04 before adopting it.

### C-03 — Degraded operation against a small individual brain

- **Requirements:** IBR-012, SBR-011, IBR-008, COG-001.
- **Conflict:** If reasoning lives in the Shared Brain, an individual without it can do almost nothing; if it can do much without it, it is not small.
- **Recommendation:** Define degraded mode as the reactive cycle: perceive, regulate, retrieve, act on known procedures, record, queue requests, and state what is unavailable. No free conversation or novel problem solving. Put this definition in ADR-0001.

### C-04 — Timeline rewind and branching against one Shared Brain

- **Requirements:** TIME-002, TIME-004, WORLD-006, INV-002, SBR-008.
- **Conflict:** If a timeline is rewound, knowledge contributed to the Shared Brain after the checkpoint is "future" knowledge. If the Shared Brain is truly single across branches, the future leaks into the past.
- **Options:** (a) one Shared Brain *per timeline*: each checkpoint pins a knowledge version and a branch continues from that version; (b) one Shared Brain across all timelines, accepting the leak; (c) a common base model shared by all timelines, with per-timeline knowledge versions.
- **Recommendation:** (c). The model is common; contributed knowledge is versioned per timeline. This needs the founder's agreement that "one logical Shared Brain" means one per timeline for contributed knowledge. Record the knowledge-version pointer in every checkpoint from Phase 1 so the choice stays open.

### C-05 — Forgetting, imperfect recall and deletion against audit, replay and accuracy

- **Requirements:** MEM-003, MEM-008, MEM-009, DATA-007 against INV-005, NFR-005, WORLD-008, MEM-007, MEM-012.
- **Conflict:** Memory must be fallible and deletable, yet everything must be traceable and replayable.
- **Recommendation:** Two layers. An administrator-only event log is the ground truth for audit and replay. The individual's accessible memory is a separate layer that can decay and be corrected. Decide three things in ADR-0007: whether deliberate distortion is simulated or only forgetting; whether "deletion" removes log content (breaking replay from that point) or only access; who may order it.

### C-06 — Whole-life simulation against CPU thinking cost

- **Requirements:** §9.1 life stages, DEV-001, accelerated time (§16.3), INV-006.
- **Conflict:** On the estimates in `docs/CPU_BENCHMARK_PLAN.md`, ten deliberations per simulated day is about 3,650 a year, or roughly 5–12 hours of machine time per individual-year on a 16-core machine with nothing else running. Twenty simulated years for one individual would take roughly 4–10 days. These are estimates, not measurements, and the available machine is much smaller.
- **Recommendation:** Event-driven time. Routine periods are advanced by the reactive layer and rule-based state updates; deliberation is spent on salient events. Agree the time model (E-13) before Phase 4.

### C-07 — Professional work against small CPU models

- **Requirements:** §11.3 professions, SKILL-002, ATS-007, ATS-008, §15.
- **Conflict:** A 2–5-billion-parameter model cannot produce professional-quality software engineering, architecture or design work.
- **Recommendation:** Keep the competency framework. Scope assessments to small, deterministically checkable tasks. Do not describe outputs as professional-grade. Founder decision MD-05 (whether stronger external models may be used anywhere) changes this.

### C-08 — "Three-brain" against two brains

- **Requirements:** §24 Phase 0 deliverables, §28.1, against §1.1, INV-001, INV-002, §31.
- **Conflict:** The document twice says "three-brain" and everywhere else describes two.
- **Recommendation:** Confirm that "three" means individual brain, Shared Brain, and body/world subsystems. ADR-0001 assumes this.

### C-09 — Roadmap inconsistencies

- **Requirements:** §24, §30, ATS-012, ATS-016, TIME-001, SAFE-001 … 004.
- **Conflict:** (i) The MVP of §30 includes learning and collaboration, which Gate 1 does not. (ii) ATS-012 and ATS-016 belong to no gate. (iii) Time, checkpointing and safety controls are needed in Phase 1 but appear in Phase 7 or nowhere.
- **Recommendation:** The seven proposals in `docs/ROADMAP.md` §3.1.

### C-10 — Reproducibility against non-deterministic model execution

- **Requirements:** NFR-006, GEN-007, WORLD-008, TIME-002, ATS-015.
- **Conflict:** The inference runtime does not guarantee identical output across batch sizes or with caching.
- **Recommendation:** Distinguish *replay* (exact, from recorded outputs) from *re-execution* (reported as variance over seeds). Everything outside the model is deterministic under a seed.

### C-11 — Per-individual neural adapters against Shared Brain evolution

- **Requirements:** SBR-008, IMP-005, IBR-009.
- **Conflict:** An adapter is valid only for the model it was trained on. Replacing the Shared Brain's model would erase that part of every individual.
- **Recommendation:** If adapters are adopted, the individual's stored experience remains the source of truth and adapters are regenerated from it. This is a reason to prefer controller-only learning first.

### C-12 — Rich perception against CPU

- **Requirements:** §8.1 (vision, hearing, speaker separation, prosody), INV-006, CPU-M-006.
- **Recommendation:** Typed symbolic percepts from the simulator, with noise and viewpoint limits. Raw image and audio perception is explicitly optional.

### C-13 — One shared model against individuality

- **Requirements:** INV-003, IBR-002, SBR-012, SKILL-004, SOC-004.
- **Conflict:** Not a contradiction in the text but in the mechanism: the shared model has one style, one set of biases and a documented tendency to agree.
- **Recommendation:** Distinctness carried by state; behaviour tests at every gate, repeated after interaction; refusal and disagreement measured explicitly (AT-SOC-03).

### C-14 — Evaluation independence against a single model

- **Requirements:** §4.3, COG-005, §21.2, CREA-003, ECON-007.
- **Recommendation:** Deterministic checkers first; an independent judge with measured human agreement otherwise; non-author sign-off.

### C-15 — The genotype analogy

- **Requirements:** DNA-002, DNA-006, GEN-005, §14.3 field list.
- **Conflict:** (i) The candidate fields mix inheritance with platform version and environment configuration, which are not inherited traits. (ii) "Inherited validated knowledge" is cultural transmission, not genetic. (iii) DNA-006 asks about "harmful trait amplification", but amplification needs selection, and no rule says who reproduces.
- **Recommendation:** Three records: genotype (continuous trait priors with bounded noise), cultural inheritance (knowledge references), and creation configuration (versions, environment). Define the selection rule, or state that there is none and measure drift.

### C-16 — Contribution credit against privacy

- **Requirements:** SBR-009 against §10.4.
- **Conflict:** Attributing a shared lesson to an individual reveals that the individual had some relevant experience.
- **Recommendation:** Credit is visible to administrators by default and to other individuals only by policy.

### C-17 — Tamil against small models

- **Requirements:** §13.2, LANG-002, founder decision on first language.
- **Recommendation:** Measure before scheduling. The cultural package can proceed in English with Tamil terms if Tamil generation proves inadequate; that is the founder's choice.

### C-18 — Requirements without IDs

- **Conflict:** About 45 normative lists and paragraphs have no ID, including all the capability domain lists, the autonomy limits and the prohibited shortcuts. They cannot be traced and are the easiest to lose.
- **Recommendation:** Change request CR-001 to assign IDs. Until then they are tracked as provisional clusters in the traceability matrix §30.

---

## 5. Unsupported or weakly supported assumptions

| ID | Assumption in the master document | Evidence | Treatment |
|---|---|---|---|
| U-01 | Human-like capabilities "emerge from the interaction" of the subsystems (§1) | No evidence located; audits find claimed emergence often disappears under controls | A hypothesis. Ablations at every gate. |
| U-02 | Modelling body state and interoception materially improves behaviour | Theoretical for interoceptive inference; small effects for embodiment | Add variables only on ablation evidence (E-09) |
| U-03 | Responsive caregiving is a transferable developmental mechanism for artificial learners | Human intervention effects are modest; the specific mechanism is untested; no evidence for artificial learners | Experiment E-17; null result acceptable |
| U-04 | Sleep-like consolidation benefits memory and learning | Moderate, task-dependent in humans; computational argument is sound | Experiment E-10; justify computationally |
| U-05 | Affective states can be recognized from behaviour and represented as categories | Recognition is unreliable without context; categories lack signatures | Uncertain inference; categories as labels |
| U-06 | A list of personality dimensions is a sound model | Structure is culture-dependent; five versus six factors disputed | Engineering choice, declared as such; behaviour tests |
| U-07 | A small individual brain plus a shared substrate will outperform independent agents (open question 19) | Untested; multi-agent results are often negative | Four-arm comparison (E-07); justify on persistence and isolation |
| U-08 | Individuals can plan and reason about others' minds | Small models largely cannot | Symbolic validation; stored uncertainty; modest tests |
| U-09 | Individuals can know what they do not know | Model-stated confidence is overconfident; small models need special training | Controller-computed confidence (E-11) |
| U-10 | Development proceeds through life stages that constrain capability | Stage theories contested; abilities peak asynchronously | Per-capability gating |
| U-11 | Cognition divides into fast reactive and deliberative | Contested as psychology | Architecture pattern only |
| U-12 | Groups of individuals solve problems better than one | Frequently false for language-model agents at equal compute | Measure (E-15); no default expectation |

---

## 6. Feasibility

### 6.1 Requirements that are not achievable as literally written

Nothing here is removed. Each stays in the traceability matrix marked F4, with the reduced form that is achievable.

| # | As written | Why not | Achievable form |
|---|---|---|---|
| 1 | Individuals acquire language developmentally | Contradicts a pretrained shared model; from-scratch training reaches grammar only | Proficiency tracked by test; world-specific vocabulary; gated exposure |
| 2 | Individuals perform professional work across twelve professions | Beyond CPU-sized models | Small checkable tasks within a competency framework |
| 3 | Vision, hearing, speaker separation and prosody on the CPU core | Additional heavy models | Symbolic percepts; raw perception optional |
| 4 | A whole life simulated with deliberation throughout | Thinking cost (C-06) | Event-driven time |
| 5 | Reliable theory-of-mind and calibrated self-knowledge from the model | Small-model limits | Stored uncertainty; controller-computed confidence |
| 6 | Bit-exact reproducibility of model-driven runs | Runtime behaviour | Exact replay; statistical re-execution |
| 7 | A guarantee that a language model never reveals or is never influenced by untrusted text | No such behavioural guarantee exists | Structural guarantees: private data never enters another party's context; privileges are enforced outside the model |
| 8 | Large populations that all think frequently | Throughput | Rare deliberation at scale |
| 9 | Fourteen organ systems with scientific validity | Scope and evidence | Tiers T1–T2 with declared limits |
| 10 | Online weight-level learning for every individual | CPU training cost | Offline, optional, experimental |

### 6.2 Gaps — things the specification needs and does not have

| ID | Gap | Proposed remedy |
|---|---|---|
| G-01 | No model of how simulation time, wall-clock time and thinking relate | E-13; a section in the architecture |
| G-02 | Body, need and affect signals are required by the individual brain in Phase 1 but defined in Phase 4 | Interface stubs in Phase 1 |
| G-03 | No capability-gating mechanism | ADR-0005 |
| G-04 | Prompt injection is covered for documents and tools, not for messages between individuals, an individual's own memories, or shared contributions | AT-SAFE-07; proposed new requirement |
| G-05 | Contribution governance is thin: who reviews, whether the contributor consents, what de-identification means, how a shared item is retracted | Proposed new requirements; AT-SB-03 |
| G-06 | Side channels through the shared runtime (caches, slot files, logs, indexes) and the policy for what an individual may say in conversation | AT-SB-04, AT-SOC-04 |
| G-07 | No policy on how entities are treated: simulated distress, deprivation, termination, and being deceived about the administrator (§4.1) | A short precautionary policy. This makes no claim that entities can suffer; it responds to scientific uncertainty and to reputational risk |
| G-08 | Bias is prohibited in the schema but not tested in behaviour, where the shared model brings its own | Counterfactual tests AT-BODY-03, AT-CULT-03 |
| G-09 | No authority or sourcing rule for cultural content | Named human reviewer; a model is not a source |
| G-10 | Human capabilities listed in §3 | CR-003 |
| G-11 | No evaluation harness or rule for building fresh test items | Built first in Phase 1 |
| G-12 | Little on protecting real users who interact with entities | No external users in the MVP; policy before any are admitted |
| G-13 | No rule for simultaneous actions and ordering in the world | World design, Phase 4 |
| G-14 | No versioning or migration rule for individual-brain state (the genotype has one) | Proposed new requirement |
| G-15 | No requirement on licences of model weights and libraries | ADR-0002 |
| G-16 | No wall-clock or energy budget for experiments | Set with the CPU baseline |

---

## 7. Founder decisions

### 7.1 Needed now, before Phase 1 can be designed

| # | Decision | My recommendation |
|---|---|---|
| 1 | Is state-based individuality an acceptable "small individual brain", or must each individual own neural parameters from the first prototype? (ADR-0001) | State-based first; test adapters in Phase 2 |
| 2 | What counts as learning? (C-02) | Durable, experience-caused state change with held-out gain and a removal control |
| 3 | How is development reconciled with a pretrained model? (C-01) | Headroom + world-specific + gated capabilities; say so openly |
| 4 | Does "three-brain" mean two brains plus body/world? (C-08) | Yes |
| 5 | Approve the seven roadmap proposals? (C-09) | Yes |
| 6 | Approve Phase 0b: download candidate models and build an inference runtime on the reference machine? | Yes; it is the highest-value next step |
| 7 | Who independently reviews these documents? | A person, or a different model with a human check |
| 8 | Approve change requests CR-001 (IDs for unnumbered requirements), CR-002 (two citation corrections), CR-003 (missing capabilities as candidates)? | Yes |

### 7.2 The fourteen decisions of master §29

| ID | Decision | Recommendation or what I need |
|---|---|---|
| MD-01 | CPU reference hardware | Benchmark the available 4-vCPU machine as the floor; then choose |
| MD-02 | Initial population | Two; next scale target ten |
| MD-03 | Individual brain implementation | See 7.1 #1 |
| MD-04 | Shared Brain implementation | One local model plus governed knowledge and a capability registry |
| MD-05 | External models | Not at runtime. Allow for offline authoring of curricula and test items only if you accept that those artifacts then need licence and provenance records |
| MD-06 | First language | English for Gates 1–3; Tamil scheduled after it is measured |
| MD-07 | First world | None until Phase 4; then a small symbolic world |
| MD-08 | Body fidelity | Energy and fatigue only, as the MVP "should have" |
| MD-09 | Male and female initial profiles | Two profiles that differ in goals, memories, traits and skills; sex and gender recorded as separate fields that drive nothing by default; counterfactual bias test |
| MD-10 | Culture package | I need: which traditions, region, community, period, and a named reviewer |
| MD-11 | Economy | Defer to Phase 7 |
| MD-12 | Generation | Defer to Phase 6; creation by administrator only until then |
| MD-13 | Time control | Pause, step, checkpoint and restore in Phase 1; branching in Phase 7; C-04 decided before then |
| MD-14 | Data governance | Private by default; C-05 decided before Gate 2 |

### 7.3 Later, before the phase that depends on them

Timeline and Shared Brain semantics (C-04); deletion and audit (C-05); entity-treatment policy (G-07); whether sexuality and pair-bonding are in scope; the selection rule for reproduction (C-15).

---

## 8. Limits of this review

1. **Not independently reviewed.** One AI agent produced it in one session.
2. **Literature depth.** Sources were found by automated search. Most were checked at abstract or metadata level; few were read in full. The register marks each. Before any ADR relies on a source marked metadata-only, it must be read.
3. **Not researched in this pass:** creativity and aesthetics; economics and institutions; world and hazard simulation; simulation of disease; sandbox technologies beyond a brief survey; the legal position on model licences.
4. **No measurements.** Every performance figure is someone else's or an estimate.
5. **Recent sources.** Several 2026 preprints support the homogenization and small-model findings; they have had little time for replication.
6. **My own bias.** The recommended design is the one I find most tractable. The comparison arms and disconfirmation conditions in ADR-0001 exist so that the evidence, not my preference, decides.

---

## 9. Approval requested

I am asking for approval of two things, and nothing else:

1. **The architecture direction** in ADR-0001, by answering its question.
2. **The Phase 0 deliverables** as a draft baseline, subject to independent review, with Phase 0b authorized or declined.

No coding starts on either approval. The next artifacts would be the measured CPU baseline, the data and memory model, the safety document and the Phase 1 interface specifications — each for your approval before implementation is handed to Codex.

---

## 10. Reconciliation after the founder's decisions of 2026-11-30

### 10.1 Issues closed or changed by the decisions

| Issue | Outcome | By |
|---|---|---|
| ADR-0001 question — meaning of "small individual brain" | State-based individuality approved, with six required properties; trainable components investigated in Phase 2 | D1 |
| C-02 — what counts as learning | Decided: durable, experience-caused, held-out improvement against a baseline, reduced on removal; retrieval distinguished from learning | D2 → ADR-0005 |
| C-01 — pretrained model against development | Decided: full transparency; capability unlocking never presented as infant-level acquisition; inherited capability, acquired knowledge and personal experience kept separate; three research directions opened | D3 → ADR-0005 |
| C-08 — "three-brain" | Closed: two brains; body and world are connected subsystems. Master wording and the ADR file name still to be corrected (unresolved matter U-1) | D4 |
| C-09 — roadmap inconsistencies | Approved in principle; detail presented for final approval in the decision log annex. `docs/ROADMAP.md` §3 not yet changed | D5 |
| C-18 — requirements without IDs | Closed: master v0.2 assigns 401 list-item IDs and 32 prose-requirement IDs; the matrix has one row for each of 708 IDs | D8 |
| CR-002 — citation metadata | Closed: two citations repaired; all 14 master references verified (ACT-R from an archived copy) | D8 |
| CR-003 / G-10 — missing capabilities | Recorded in `research/organization/RESEARCH_CANDIDATE_BACKLOG.md`; none in MVP scope | D8 |
| R-006, C-06 — CPU feasibility unmeasured | Benchmark authorized and in progress; no conclusion yet | D6 |
| Independent review | Still open; charter prepared | D7 |

### 10.2 Documents and their state

| Document | State after reconciliation |
|---|---|
| `docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md` | v0.2: IDs and citations only; change record in its Appendix C; v0.1 archived |
| `docs/decisions/DECISION_LOG.md` | New: D1–D8, the seven roadmap changes in full, unresolved matters |
| `docs/decisions/ADR-0001-two-brain-boundaries.md` | Approved |
| `docs/decisions/ADR-0005-learning-and-development.md` | New: Approved (D2, D3); mechanisms proposed |
| `docs/decisions/ADR-0002-shared-brain-model-and-runtime.md` | Not written: no model decision until the full benchmark is complete (FD-012) |
| `docs/decisions/ADR-0006-timelines-and-shared-brain.md`, `docs/decisions/ADR-0007-forgetting-deletion-audit.md` | New: Approved (FD-007, FD-006) |
| `docs/DATA_AND_MEMORY_MODEL.md` | New: proposed specification |
| `docs/SECURITY_AND_SAFETY.md` | New: proposed specification |
| `docs/reviews/INDEPENDENT_REVIEWER_CHARTER.md` | New: prepared; no reviewer appointed |
| `research/organization/RESEARCH_CANDIDATE_BACKLOG.md` | New |
| `docs/CPU_BASELINE_REPORT.md` | Pending: the benchmark is running; no report exists yet |
| `docs/REQUIREMENTS_TRACEABILITY.md` | v0.2: 708 rows; coverage check passes |
| `requirements/acceptance-tests/ACCEPTANCE_TESTS.md` | v0.2: AT-LRN-09 added; gate table unchanged pending D5 final approval |
| `docs/ARCHITECTURE_OVERVIEW.md` | Status and learning text updated to the decisions; CPU section points to measurements |
| `docs/ROADMAP.md` | Phase 0 status updated; §3 unchanged pending D5 final approval |
| `docs/RESEARCH_REGISTER.md` | v0.2: master references re-verified |
| `docs/RISKS_AND_DEPENDENCIES.md` | Updated for the measured baseline |

### 10.3 Second round of founder decisions (FD-001 … FD-012, 2026-11-30)

| Issue in this review | Outcome | By |
|---|---|---|
| C-08 wording | Master v0.3 corrects both phrases; ADR-0001 renamed `docs/decisions/ADR-0001-two-brain-boundaries.md`. The discussion of "three-brain" in §4 and §7 above is historical and superseded | FD-001 |
| C-09 roadmap | All seven changes approved with boundaries; `docs/ROADMAP.md` §3 and the gate table updated | FD-002 |
| C-05 forgetting, deletion, audit | Decided: forgetting only in the MVP; deletion defined with scope; audit content-free → ADR-0007 | FD-006 |
| C-04 timelines | Decided: branch-pinned Shared Brain releases → ADR-0006 | FD-007 |
| C-14 thresholds | All proposed values are provisional; seven hard invariants added | FD-004 |
| G-07 entity treatment | Adopted in principle; wording under founder review | FD-005 |
| C-17 Tamil | Tamil is the first language; it must be benchmarked directly | FD-008 |
| C-15 inheritance | Direction set: multi-factor, many small contributions | FD-010 |
| Master §29 decisions (MD-06, MD-07, MD-10 … MD-13) | Directions set | FD-008 … FD-010 |
| External models offline | Permitted for authoring under nine controls | FD-011 |
| Model and reference machine | Open until the full benchmark | FD-012 |

Note on labels: the fourteen decisions of master §29 are now called MD-01 … MD-14 in this document set; FD-001 … FD-012 are the founder's decisions of 2026-11-30.

### 10.4 What remains before Gate 0 can pass

1. The complete reproducible benchmark report with Tamil and English tasks, then the model and reference-machine decision (FD-012).
2. Nomination of the independent human reviewer and that reviewer's report (FD-003).
3. The founder's review of the entity-treatment wording (FD-005) and of the provisional threshold table (FD-004).
4. Phase 1 interface specifications and the learning-headroom check (E-06).
5. The founder's final review of the reconciled deliverables.

The open items are listed in `docs/decisions/DECISION_LOG.md`.
