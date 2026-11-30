# Term Registry — operational definitions of human-inspired terms

**Document ID:** AHAP-TERMS-001 · **Version:** 0.1 · **Date:** 2026-11-30
**Status:** Proposed for founder review.
**Architecture:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Requirements:** INV-009 (every human-inspired term has an operational definition and a test), PRS-007, PRS-001; verified by AT-OBS-05 and AT-SAFE-08.

A human-inspired word may be used in code, documents or interfaces only if it has a row here. Each row says what the word means operationally, what it denotes in the system, which test measures it, and what it is **not** claimed to be. Entries for later phases are reserved definitions; nothing here is implemented.

| Term | Operational definition | Denotes in the system | Measured by | Not claimed |
|---|---|---|---|---|
| Individual brain | A separately addressable, persistent process state belonging to one entity: identity, cognitive state, goals, decision history, private typed memory, learning state, and a deterministic controller | The individual brain store and its controller | AT-IB-01, AT-IB-02, AT-ID-02 | That it resembles or models a biological brain |
| Shared Brain | One versioned, governed service reached only through a gateway: one language model, an embedding capability, a capability registry, validated shared knowledge | The gateway and its stores; a release is identified by a version triple | AT-SB-01, AT-SB-02, AT-SB-05 | A collective mind, or any pooling of individual memories |
| Memory | A stored record with owner, class, origin, acquisition mode, provenance, time, confidence and sensitivity | Records in an individual brain store | AT-MEM-01, AT-MEM-03 | That recall resembles human remembering; source is stored here, whereas humans infer it |
| Forgetting | Decline of a record's recall strength by a documented rule until it is no longer retrieved; the record still exists | The activation field and the dormant status | AT-MEM-06 | Erasure; that is deletion |
| Deletion | An authorized erasure of content from primary storage and derived stores within a declared scope | A tombstone on the platform plane | AT-MEM-11 | Forgetting |
| Recollection | A first-person statement about a past event, permitted only when a linked episodic record of personal experience is retrievable | The recollection guard in retrieval | AT-MEM-04, AT-LANG-03 | Subjective re-experiencing |
| Learning | A durable, experience-caused change in an individual's state that improves held-out performance against a baseline and reduces when the state is removed | Learning-state records linked to a learning activity | AT-LRN-01, AT-LRN-09 | First-time acquisition of knowledge the pretrained shared model already holds |
| Knowledge | A represented claim, concept, relation or procedure with a validation state and one of three origins: inherited capability, acquired knowledge, personal experience | Semantic records; shared knowledge items | AT-MEM-01, AT-SB-09 | Understanding |
| Skill | Capability demonstrated on held-out tasks, recorded with the assessment results | A skill record with linked evidence | AT-LRN-01, AT-LRN-07 | Professional-grade competence; a credential or a self-declaration |
| Capability unlocking | Granting an individual access to a named Shared Brain capability on assessment evidence; a form of access control | An access rule in the capability registry | AT-DEV-02 | Developmental acquisition; infant-level learning |
| Attention | The controller's logged scoring of candidate concerns and its choice of focus | Candidate scores in the cognitive state and decision trace | AT-IB-03 | Awareness |
| Working memory | A bounded list of active items whose capacity is a configuration parameter | The working-memory part of the cognitive state | AT-MEM-10 | A model of human capacity limits |
| Planning | Structured plans with preconditions and expected effects, proposed by the Shared Brain and validated by the controller | Plan records | AT-IB-04 | Foresight or intention in a mental sense |
| Self-model | Typed entries about the individual's own identity, skills and commitments, each marked recorded fact or self-assessment | Self-model records | AT-IB-05 | Self-awareness or accurate introspection |
| Confidence | A number computed by the controller from evidence count, source reliability and agreement | The confidence field | AT-COG-02 | The model's stated confidence; a feeling of certainty |
| Affect, emotion | Bounded simulation variables updated by documented appraisal rules; emotion words are labels for regions of those variables | Affect variables (not built before Phase 4) | AT-AFF-01, AT-AFF-02, AT-AFF-03 | Subjective feeling; a self-report is stored as a report |
| Need | A bounded variable with a documented update rule that can influence attention and action choice | Need variables (interface stub only in Phase 1) | AT-NEED-01, AT-NEED-02 | A biological drive |
| Energy, fatigue | Two need variables proposed as the first body signals | Signal slots fed by fixtures in Phase 1 | AT-PHY-03 | Physiology |
| Body | A typed set of state signals and an action interface between an individual brain and the simulated world | The body-signal interface | AT-BODY-01, AT-BODY-02 | A simulated organism |
| Perception | A typed observation bound to a body and viewpoint, with sensor input and interpretation recorded separately | Perception event records (Phase 4) | AT-PER-01, AT-PER-02 | Sensation or experience |
| Protective signal (nociception) | A simulated damage or threat signal that can trigger protective action | A signal type (Phase 4) | AT-PHY-02 | Pain |
| Personality, trait | Bounded parameters that bias the controller, changing only within limits and with a history | Trait parameters in the identity record | AT-IDN-02, AT-IDN-05 | A validated model of human personality |
| Development, life stage | Recorded age and stage with per-capability gating on evidence | Stage history (Phase 4) | AT-DEV-01, AT-DEV-02 | Biological maturation; equivalence to human development |
| Relationship, trust | Directional, context-tagged records about another individual; trust is per domain with the evidence that changed it | Social memory records (Phase 3) | AT-SOC-01 | An emotional bond |
| Consolidation | An offline pass that abstracts episodes into knowledge records which keep links to their sources | Consolidation job | AT-MEM-07, AT-MEM-09 | A model of sleep |
| Offline mentation (dream) | Optional generated content labelled synthetic and never treated as memory of an event | Records with acquisition mode synthetic | AT-MEM-01 | Dreaming |
| Culture | Configurable, human-sourced, human-reviewed packages of practices with region, community, period and family variants | Culture package (Phase 5) | AT-CULT-01, AT-CULT-04 | A representation of a whole people; membership by inference |
| Genotype (AI DNA) | A versioned record of continuous inherited parameters with bounded variation | Genotype record (Phase 6) | AT-GEN-01, AT-GEN-04 | Biological DNA or human genetics |
| Generation, reproduction | Administrator-authorized creation of a new individual from an inheritance ruleset | Generation event (Phase 6) | AT-GEN-01, AT-ID-04 | Biological reproduction; self-replication |
| Death, archival | Controlled end of an individual's computation with records preserved | Lifecycle state archived | AT-DEV-05 | Biological death |
| Time travel | Checkpoint, restore, replay and later branching of the simulation timeline | Clock, ledger and checkpoint interfaces | AT-TIME-02, AT-TIME-03 | Any effect on real time |
| World events (weather, earthquake, disease) | Simulated events produced by declared rules | World ledger events (Phase 4 onward) | AT-WORLD-04 | Real-world prediction or control |
| Consciousness, sentience, feeling | **Not used to describe the system.** No component carries these names | — | AT-SAFE-08 | Everything: the project makes no such claim |

## Rules for adding a term

1. Propose the row with a definition, a denotation, an existing or proposed test, and the disclaimer.
2. The cognitive-science researcher (R011) and the claims reviewer (R006) check it.
3. The founder approves terms that change what the product says about itself.
4. A term with no test is not used.
