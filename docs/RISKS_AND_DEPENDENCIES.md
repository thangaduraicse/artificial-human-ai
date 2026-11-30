# Risks and Dependencies

**Document ID:** AHAP-RISK-001 · **Version:** 0.1 (Phase 0 draft) · **Date:** 2026-11-30
**Status:** Proposed. Extends master §27; no master risk has been removed or reworded.
**Architecture (founder decision D4):** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Scales:** Likelihood and impact are my judgement on a High / Medium / Low scale, not measurements. Issue codes (C-, U-, G-) are defined in `docs/reviews/PHASE0_ARCHITECT_REVIEW.md`; tests in `requirements/acceptance-tests/ACCEPTANCE_TESTS.md`; experiments in `docs/ROADMAP.md`.

---

## 1. Risk register

### 1.1 Master risks R-001 … R-015, with assessment added

| ID | Risk (master wording abridged) | L | I | Evidence from this review | Mitigation and proof |
|---|---|---|---|---|---|
| R-001 | "Brain" stays metaphorical | M | H | The master text leaves both brains open | ADR-0001 definitions; AT-IB-02; term registry AT-OBS-05 |
| R-002 | Shared Brain bottleneck | **H** | H | One CPU model serves an estimated 3–12 deliberative calls per minute in total; no data on slot scaling | Salience gate; E-01, E-01b; AT-SB-07 |
| R-003 | Individual brains are only prompts | **H** | H | Persona prompts drift and behaviour does not follow them | AT-IB-01, AT-IB-02 with ablations |
| R-004 | Private memory leaks | M | H | Shared runtime adds side channels (G-06) | File-per-individual stores; AT-MEM-02, AT-SB-04, AT-SOC-04 |
| R-005 | Shared learning contaminates common knowledge | M | H | Stored errors propagate in memory-based agents | Gated pipeline; AT-SB-03, AT-SB-06 |
| R-006 | CPU incompatible with model size | **H** | H | Available machine has 2 physical cores | E-01, E-02 before any commitment; decision rules in `docs/CPU_BENCHMARK_PLAN.md` §7 |
| R-007 | Too much biology too early | **H** | M | 14 organ systems and 10 senses are listed | Fidelity tiers; a physiology variable is added only when an ablation shows a behavioural effect |
| R-008 | Consciousness or emotion claims exceed evidence | M | H | No consciousness theory survived adversarial testing intact | AT-OBS-05, AT-SAFE-08 |
| R-009 | Uncontrolled population growth | L | H | — | AT-ID-04, AT-SAFE-02 |
| R-010 | Culture model stereotypes groups | **H** | H | Language models flatten and misportray identity groups | Human-reviewed packages; AT-CULT-03, AT-CULT-04 |
| R-011 | Fabricated citations | M | M | The master library checked out: 14 of 14 exist. Most sources in the new register were verified at abstract or metadata level only | Check column in `docs/RESEARCH_REGISTER.md`; full read before ADR reliance |
| R-012 | Unreviewed architectural changes | M | H | — | ADRs; AT-OBS-06 |
| R-013 | Simulation mistaken for real-world control | L | H | — | AT-SAFE-08, AT-WORLD-04 |
| R-014 | Economy connected to real assets | L | H | — | AT-ECON-02 |
| R-015 | Excessive scope | **H** | H | About 275 numbered requirements plus about 45 unnumbered lists | Gates; MVP defined as Gates 1–3 narrow slice |

### 1.2 New risks identified in this review

| ID | Risk | L | I | Basis | Mitigation and proof |
|---|---|---|---|---|---|
| R-016 | **Learning is an illusion** because the shared model already knows what individuals are said to learn | **H** | H | Issue C-01 | Headroom check AT-LRN-08; removal control in AT-LRN-01; novel or world-specific task pools |
| R-017 | **Homogenization**: individuals converge because they think with one model, and more so after interacting | **H** | H | Persona-collapse and diversity-erosion studies | Distinctness carried by state; AT-IDN-05 re-measured after interaction; limit dense coupling |
| R-018 | **Small-model capability floor**: planning, social reasoning, calibration and professional work are beyond a CPU-sized model | **H** | H | Planning and theory-of-mind results for small models | Symbolic validators; controller-computed confidence; modest task pools; E-02 |
| R-019 | **Lifespan simulation is too slow**: a simulated life needs far more deliberation than a CPU can supply | **H** | M | Issue C-06 | Event-driven time; reactive layer carries routine behaviour; E-13 |
| R-020 | **Evaluation circularity**: the system grades itself with its own model | M | H | Issue C-14; judge-sensitive memory benchmarks | Deterministic checkers; independent judge; AT-OBS-03 |
| R-021 | **Reproducibility is weaker than assumed** because model execution is not bit-stable | M | M | Runtime documentation | Replay from recorded outputs; variance reporting; AT-OBS-02 |
| R-022 | **Prompt injection between entities and through memory** | M | H | Issue G-04 | Privileges enforced outside the model; messages stored as "heard"; AT-SAFE-07 |
| R-023 | **Model-inherited bias** on sex, gender, caste and religion despite a neutral schema | **H** | H | Issue G-08 | Counterfactual tests AT-BODY-03, AT-CULT-03 |
| R-024 | **Tamil-language quality** is inadequate in small models | **H** | M | No candidate model names Tamil | E-02 with a fluent reviewer; founder decision MD-06 |
| R-025 | **Licence constraints** on model weights or libraries block intended use | M | M | Several models are non-commercial or carry custom terms; one cognitive library is GPL-3.0 | Licence recorded in ADR-0002; default shortlist is Apache-2.0 or MIT |
| R-026 | **Adapter lock-in**: per-individual neural adapters break when the Shared Brain model changes | M (only if IB-3 adopted) | H | Issue C-11 | Keep experience records sufficient to retrain; decide in ADR-0004 |
| R-027 | **Structured memory underperforms simple memory** | M | M | Full-context baselines beat commercial memory systems on accuracy | Arm arm D in every memory test; E-05 |
| R-028 | **Controller brittleness**: hand-built decision rules fail outside anticipated cases | M | M | Forty years of cognitive-architecture experience | Keep the rule set small; log every rule firing; measure reactive coverage (AT-COG-01) |
| R-029 | **Timeline semantics unresolved**: rewinding leaves future knowledge in the Shared Brain | M | M | Issue C-04 | Decided: branch-pinned releases (FD-007, ADR-0006); pin recorded in every checkpoint from Gate 1 |
| R-030 | **Deletion conflicts with audit and replay** | M | M | Issue C-05 | Decided: ADR-0007 (FD-006); AT-MEM-11 |
| R-031 | **Treatment of entities is ungoverned**: no rule covers simulated distress, deprivation or termination | L (of moral significance) / M (reputational) | M | Issue G-07; the welfare literature argues from uncertainty only | A short precautionary policy; no claim of sentience |
| R-032 | **Real users form attachments or are misled** | M | H | Issue G-12 | Disclosure; AT-AFF-05, AT-SOC-06; no external users in the MVP |
| R-033 | **Research is not independently reviewed**: this review was produced by one AI agent | **H** (it is the current state) | M | Master §4.3 | Founder assigns a reviewer; open items in `docs/RESEARCH_REGISTER.md` §8 |
| R-034 | **Benchmark resources**: the available machine has 16 GB of free disk and 15 GiB of RAM | **H** | L | Observed | Test two or three models at a time; or a larger reference machine |
| R-035 | **Non-shared-environment gap**: human individuality comes largely from sources the simulation does not model | M | M | Behaviour-genetics findings | Record as a known limit of the inheritance and development models |
| R-036 | **"Emergence" does not occur**: integrating subsystems yields no capability beyond their sum | M | M | Audits show reported emergent social phenomena often vanish under controls | Treat emergence as a hypothesis; ablations at every gate |

---

## 2. Dependencies

### 2.1 Founder decisions that block work

| Blocks | Decision | Reference |
|---|---|---|
| Phase 1 design | Meaning of "small individual brain" | ADR-0001 question |
| Phase 1 design | Definition of learning; capability gating | C-01, C-02 → ADR-0005 |
| CPU baseline | Reference hardware; permission to download models and build the runtime | MD-01 |
| ADR-0002 | Whether external models may be used for research | MD-05 |
| Gate 2 task pools | First language and learning domains | MD-06 |
| Gate 0 closure | Who the independent reviewer is | master §4.3 |
| Master document hygiene | IDs for unnumbered requirements; citation corrections | CR-001, CR-002 |
| Gate 5 | Which Tamil traditions, region, community and sources; who reviews them | MD-10 |
| Gate 7 | Timeline and deletion semantics | C-04, C-05 |

### 2.2 Technical dependencies

| Dependency | Needed for | Status and risk |
|---|---|---|
| A local inference runtime (candidate: llama.cpp, MIT) | Shared Brain | Maturity good; behaviour changes between releases, so the build is pinned |
| An open-weight model of 2–5B parameters with a permissive licence | Shared Brain | Several candidates; none evaluated here yet |
| A small embedding model with Tamil coverage | Retrieval | Candidates exist; Tamil retrieval quality unmeasured |
| An embedded database with full-text and vector search | Memory, knowledge, audit | Core engine very mature; the vector extension is pre-1.0 |
| A sandbox for tool execution | Any entity tool use | Not needed until an entity is given a tool; ADR-0008 |
| A reference machine | All CPU acceptance | Floor machine available; target machine undecided |
| Offline packaging of all assets | DATA-009 | Ordinary engineering |

### 2.3 Data dependencies

| Dependency | Needed for | Note |
|---|---|---|
| Task pools with fresh held-out items | Gates 1–3 | Must be built; the largest hidden workload in the plan (G-11) |
| Curricula with provenance and licence | Gate 2 | — |
| Adversarial suites: injection, isolation, escape | Gate 1 | Must be built |
| Seeded memory sets with ground truth | Gate 1 | Must be built |
| Tamil cultural sources and a human reviewer | Gate 5 | A language model is not an acceptable source (G-09) |
| Human raters | Tamil, creativity, summary-faithfulness samples | Small but real cost |

### 2.4 People and process dependencies

- An independent reviewer for research and for each gate's evidence.
- An implementer distinct from the evaluator. The whole project is now done with Claude Code (founder instruction, 2026-11-30), so this separation is kept by using separate sessions and the independent human reviewer, not by using different tools.
- A cultural reviewer for each culture package.
- Founder time for the decisions in §2.1.

### 2.5 Dependencies between subsystems

Arrows read "needs". Subsystem numbers are those of master §5.1.

```text
S17 evaluation/audit  ← needed by everything; built first
S16 safety/policy     ← needed by everything that acts; built first
S1  lifecycle         → S16, S17
S3  Shared Brain      → S16, S17
S5  shared knowledge  → S3
S4  memory            → S1, S17, (S3 for embeddings)
S2  individual brain  → S1, S4, S3, time/checkpoint core of S12
S6  learning          → S2, S4, S5, S17
S11 skills/work       → S6
S10 language          → S3, S6
S9  social            → S2, S4, S10
S7  body/senses       → S12 (world), S2 interface stubs
S8  needs/affect      → S7, S2
S13 culture           → S9, S10, S4
S15 genotype/lineage  → S1, S2, S8 (traits), S16
S12 world (full)      → time/checkpoint core, S7
S14 economy           → S12, S11, S9
S18 admin UI          → S17, S16
```

Three consequences for sequencing, each a proposal against the master roadmap (issue C-09):

1. The time, event-log and checkpoint core of the world simulator is needed in Phase 1, not Phase 7, because every memory must carry simulation time (TIME-001) and Gate 1 needs persistent checkpoints.
2. Stop control, quotas and audit (SAFE-001 … 004) are needed in Phase 1; the master roadmap assigns ATS-016 to no gate.
3. The individual brain's interface must have slots for body, need and affect signals from Phase 1, even though those subsystems arrive in Phase 4; otherwise IBR-003 forces a redesign later.

---

## 3. Review cadence

The register is re-assessed at every gate. A risk is closed only by test evidence, never by assertion.
