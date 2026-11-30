# Research Candidate Backlog

**Document ID:** AHAP-BACKLOG-001 · **Version:** 0.1 · **Date:** 2026-11-30
**Authority:** founder decisions D3 and D8 (`docs/decisions/DECISION_LOG.md`).
**Architecture:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain (D4).

**Rule.** Nothing in this backlog is a requirement, and nothing here is in MVP scope. An item becomes a requirement only through a founder-approved change request that gives it an ID, a fidelity tier, a phase and an acceptance test. Items marked "recommend not modelling" stay listed so the decision is on record.

Status values: **Candidate** — worth a research note before a decision. **Decision needed** — a founder scope choice rather than a research question. **Not recommended** — the evidence argues against modelling it.

Sources are in `docs/RESEARCH_REGISTER.md` §7 and were verified mostly at metadata level.

---

## 1. Research directions from decision D3

| ID | Direction | Question to answer | Earliest phase |
|---|---|---|---|
| BL-R01 | Genuine incremental learning | Can an individual acquire a capability the shared model lacks, through its own trainable parameters, without damaging what it already has? Linked to experiment E-04. | 2 |
| BL-R02 | Restricted-access knowledge environments | Can a world be built whose facts, vocabulary and tools are unknown to the shared model, so that acquisition is genuine for the individual? How large must it be to support a curriculum? | 2 |
| BL-R03 | Smaller foundational models | What can a model small enough to be trained or adapted per individual on CPU actually do, and for which narrow functions would it be enough? | 2 or later |

## 2. Human capabilities absent from, or shallow in, the master document

### Cognitive

| ID | Capability | Status | Note |
|---|---|---|---|
| BL-C01 | Habit formation and automatization | Candidate | Already implicit in procedure-utility learning; bears on CPU cost |
| BL-C02 | Memory distortion, beyond forgetting | Decision needed | Simulate deliberately or not — linked to unresolved matter U-7 |
| BL-C03 | Cognitive biases and bounded rationality | Candidate | Language-model agents are documented as hyper-rational |
| BL-C04 | Confabulation and limited introspective access | Candidate | Bears on the self-model and on stored self-reports |
| BL-C05 | Habituation | Candidate | Cheap attention mechanism |
| BL-C06 | Time perception | Candidate | |
| BL-C07 | Mind-wandering and spontaneous thought | Candidate | Relates to the optional offline-mentation simulation |
| BL-C08 | Inner speech | Candidate | |
| BL-C09 | Sense of agency | Candidate | Relates to body ownership, which is listed |
| BL-C10 | Motor skill learning | Candidate | Phase 4 at the earliest |
| BL-C11 | Core number systems | Candidate | Listed only as "number, quantity" |
| BL-C12 | Tool use as a cognitive capacity | Candidate | Master text treats tools mostly as software permissions |

### Biological

| ID | Capability | Status | Note |
|---|---|---|---|
| BL-B01 | Stress physiology and cumulative load | Candidate | Add only if an ablation shows a behavioural effect |
| BL-B02 | Sickness behaviour (immune response affecting motivation and mood) | Candidate | Only if illness is simulated |
| BL-B03 | Pain affect, as distinct from the protective signal | Decision needed | Falls under the entity-treatment policy (U-8) |
| BL-B04 | Puberty and hormonal transitions | Candidate | |
| BL-B05 | Sexuality, attraction and pair-bonding | Decision needed | A scope choice; if included, non-explicit and governed |
| BL-B06 | Gut microbiome | Not recommended | Human causal evidence is weak |

### Psychological

| ID | Capability | Status | Note |
|---|---|---|---|
| BL-P01 | Mental-health variation | Candidate | Never presented as diagnosis |
| BL-P02 | Neurodiversity | Candidate | As variation in cognitive parameters |
| BL-P03 | Grief and loss | Candidate | Follows from simulated death and archival |
| BL-P04 | Mortality awareness | Candidate | |
| BL-P05 | Moral emotions (guilt, shame, pride) | Candidate | |
| BL-P06 | Boredom | Candidate | A driver of exploration |
| BL-P07 | Loneliness | Candidate | |
| BL-P08 | Willpower as a depletable resource | Not recommended | Multi-laboratory replications found an effect near zero |

### Social

| ID | Capability | Status | Note |
|---|---|---|---|
| BL-S01 | Deception and lying | Decision needed | Central to realistic social behaviour and to safety; must be governed and tested if included |
| BL-S02 | Gossip and third-party reputation | Candidate | |
| BL-S03 | Prestige versus dominance | Candidate | |
| BL-S04 | Joint attention and shared intentionality | Candidate | Foundation of collaboration and teaching |
| BL-S05 | Cumulative culture | Candidate | The human analogue of the contribution pipeline |
| BL-S06 | Natural pedagogy | Candidate | A contested theory |

### Developmental

| ID | Capability | Status | Note |
|---|---|---|---|
| BL-D01 | Non-shared environment as a source of individual differences | Candidate | The largest source in humans and the easiest for a simulation to omit |
| BL-D02 | Gene–environment interplay | Candidate | Model as diffuse, not single-factor |
| BL-D03 | Over-imitation | Candidate | |
| BL-D04 | Self-recognition | Candidate | |
| BL-D05 | Pretend play as a required developmental milestone | Not recommended | Evidence that it is causally crucial is weak; play itself remains in the master document |

## 3. Topics not yet researched

| ID | Topic | Needed before |
|---|---|---|
| BL-T01 | Creativity and aesthetics | Phase 5 |
| BL-T02 | Economics and institutions in agent simulations | Phase 7 |
| BL-T03 | World, hazard and disease simulation | Phase 7 |
| BL-T04 | Direct tests of responsive-interaction mechanisms | Phase 4 |
| BL-T05 | Independent Tamil evaluations of small models | Phase 5 |

## 4. Process

Each candidate gets a research note in the master Appendix B format before any decision. The backlog is reviewed at every gate.
