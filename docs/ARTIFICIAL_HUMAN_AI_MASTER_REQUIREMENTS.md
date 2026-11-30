# Artificial Human AI Platform
## Master Vision, Product Requirements and System Specification

**Document ID:** AHAP-MASTER-REQ-001  
**Version:** 0.3 — Foundational working specification (v0.1 plus requirement IDs for all normative items, repaired citation metadata and corrected two-brain terminology; see Appendix C)  
**Date:** 30 November 2026  
**Status:** Draft for founder review, scientific research and architecture discovery  
**Product owner:** Founder  
**Implementation environment:** Claude Code for research and specification work; OpenAI Codex for approved engineering implementation; local CPU-first execution as a core constraint

---

## 0. How to use this document

This is the master product and system requirements document for the Artificial Human AI Platform (AHAP). It is not a hiring advertisement, an implementation plan for a predetermined architecture, or a claim that artificial consciousness has been achieved.

It describes the desired system, the behaviours to investigate, the architectural invariants, the constraints, the evidence required, and the tests that must be passed. The engineering team must turn this specification into an evidence-backed architecture and a sequenced product roadmap.

### Rules for every AI coding and research agent

1. **RULE-001** — Read this document before proposing architecture or changing code.
2. **RULE-002** — Treat the requirements as the founder's intended product direction, not as proof that every requested capability is scientifically achievable.
3. **RULE-003** — Do not silently delete, reinterpret or weaken a core requirement. Record conflicts and propose options with evidence.
4. **RULE-004** — Separate **known science**, **engineering hypotheses**, **product choices**, and **speculation** in every research report.
5. **RULE-005** — Do not claim that a simulation has human consciousness, feelings, biological life, personhood or human-equivalent intelligence unless independently established by appropriate evidence. A convincing self-report is not proof of subjective experience.
6. **RULE-006** — Do not begin implementation of a major subsystem until its requirements, acceptance tests, data boundaries, safety controls and architecture decision are documented.
7. **RULE-007** — Prefer small, testable experiments over a large speculative build.
8. **RULE-008** — Every implementation task must reference one or more requirement IDs from this document or an approved change request.
9. **RULE-009** — Record decisions in Architecture Decision Records (ADRs). Do not let an agent's undocumented preference become architecture by accident.
10. **RULE-010** — Preserve individual identity, private memory and the distinction between individual brains and the shared brain.
11. **RULE-011** — Build for local CPU execution first. GPU acceleration may be optional, but must not be a hidden prerequisite for the core MVP.
12. **RULE-012** — Use source citations for scientific claims. Verify that a cited paper exists, that its authors/title/year match, and that it actually supports the claim.

### Claude Code context usage

Keep the full specification in `docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md`. Keep the root `CLAUDE.md` concise and instruct Claude Code to read this specification before working. Do not paste the entire specification into every task prompt. Claude Code's project context file should point to this document and define working rules; this document remains the detailed source of product requirements.

### Codex context usage

Keep a root `AGENTS.md` with concise engineering instructions for Codex. It should point to the master requirements and require traceability, tests, ADRs and security review. Do not assume Codex automatically reads an arbitrarily named Markdown file; use its supported project instruction mechanism.

---

# 1. Executive vision

Build a CPU-first artificial-human simulation platform capable of creating and operating a population of persistent AI individuals. Each individual has a **small individual brain** and its own identity, goals, memories, experiences, personality profile, learning history and developmental path. Every individual can also access **one common logical Shared Brain** that provides reusable foundational cognitive capabilities and approved collective knowledge.

The system should explore how human-like capabilities can emerge from the interaction of:

- an individual cognitive system;
- a common cognitive substrate;
- a simulated body and sensory interface;
- personal memory and learning;
- needs, motivation and affective state;
- language, reasoning and planning;
- a physical and social environment;
- relationships, culture and institutions;
- professional skills and productive work;
- controlled inheritance and generational development;
- a simulated economy and configurable world.

The long-term ambition is to create artificial individuals who can learn, work, collaborate, develop skills, maintain a life history, participate in communities, contribute validated knowledge to a shared resource, and produce a new generation through a controlled inheritance mechanism.

This is an ambitious research and engineering programme. It must be built in stages, with each capability measured independently. The first product milestone is not a complete artificial human or civilization. It is a credible prototype demonstrating the individual-brain/shared-brain architecture, distinct persistent identities, independent memory and learning, and collaboration between two entities on a CPU.

## 1.1 Product statement

**One logical shared cognitive brain. One small individual brain per AI entity. Many persistent individuals, each developing independently while accessing common capabilities under explicit rules.**

## 1.2 What success means

Success means building a reliable, inspectable and extensible artificial-world platform in which:

- **SUCC-001** — an AI individual is more than a prompt, persona file, role label or stateless agent session;
- **SUCC-002** — each individual has persistent state and a distinct cognitive process;
- **SUCC-003** — multiple individuals use the same logical shared brain without becoming copies of one another;
- **SUCC-004** — private memories remain private unless an explicit sharing rule authorizes disclosure;
- **SUCC-005** — learning changes an individual's demonstrated capability in measurable ways;
- **SUCC-006** — selected, validated knowledge can be promoted to the shared brain without copying every individual's life history;
- **SUCC-007** — individuals can perceive and act in a simulated environment through a body/action interface;
- **SUCC-008** — the system records provenance, decisions, learning, inheritance and world events;
- **SUCC-009** — the whole core can run on declared CPU hardware within measured resource limits;
- **SUCC-010** — the platform can be extended without rewriting the entire system for every new profession or AI individual.

## 1.3 What success does not automatically mean

A successful simulation does not establish biological life, subjective consciousness, sentience, human rights, human-equivalent emotion or a scientifically complete model of the human brain. Those are separate philosophical, scientific, legal and ethical questions. The product must describe its capabilities accurately.

---

# 2. Core architectural invariants

These are non-negotiable product invariants unless the founder explicitly changes them through a versioned decision.

### INV-001 — Individual brain per entity

Every persistent AI individual must have its own small individual cognitive subsystem. This subsystem must be separately identifiable, separately addressable and persistently associated with that entity.

It must own or control the individual's active context, personal goals, identity state, private memory access, current plans, self-model, preferences and individual adaptation state. It must be possible to suspend and restore an individual without changing another individual's identity or personal memory.

The exact implementation of a "small brain" is a research question. It may include a compact neural model, a cognitive controller, learned parameters, symbolic structures, memory interfaces or a hybrid of these. It must not be reduced to a static persona prompt.

### INV-002 — One logical shared brain

The population must share one **logical Shared Brain**. All entities access the same governed shared cognitive foundation, common capabilities and approved shared knowledge services.

"One shared brain" is a logical product invariant, not a requirement that all computation run in one process, one server, one file or one physical neural network. Internally, the implementation may use modules, caches, replicas, shards or separate services for performance and reliability, provided that they behave as one versioned and governed shared cognitive resource.

An entity must not silently fork a permanent private copy of the shared brain and then represent that copy as the common brain. Any personal adapter or individual learning state must be explicitly scoped to that entity and versioned separately.

### INV-003 — Individuality is preserved

Shared access must not merge identities, overwrite personal memories, synchronize personalities, or force identical decisions. The same shared information may be interpreted differently by individuals because of their own goals, context, knowledge, values, memories and learned skills.

### INV-004 — Distinct knowledge categories

The data model must distinguish at least:

- shared foundational knowledge;
- shared validated knowledge;
- individual acquired knowledge;
- individual episodic experience;
- individual working context;
- procedural skill and demonstrated competence;
- inherited traits and inherited information;
- beliefs, assumptions, hypotheses and unverified claims;
- system instructions and administrative configuration.

These categories must not be collapsed into a single vector store or untyped memory file.

### INV-005 — Provenance and versioning

Every important memory, learned fact, capability, inheritance item and shared-brain update must have provenance: source, acquisition method, timestamp or simulation time, confidence, validation state, owner/scope, version and any applicable access policy.

### INV-006 — CPU-first baseline

The core architecture must run on CPU-only hardware. Optional GPU support may improve performance but cannot be required for the initial individual lifecycle, memory, learning, collaboration or simulation tests.

### INV-007 — Controlled autonomy

Entities may plan and propose actions, but permissions, compute limits, external access, reproduction, shared-brain updates, purchases and irreversible actions must be governed by explicit policies and auditable controls.

### INV-008 — Simulated world boundary

World events such as earthquakes, weather, resource scarcity, disease, political change or time manipulation are simulated events. The system must never imply that it changes real weather, causes real earthquakes, alters real time or controls physical events.

### INV-009 — Research before claims

Human-inspired terminology must be mapped to measurable computational functions. A component called "emotion", "attention", "self-awareness" or "consciousness" must have an explicit operational definition and test protocol.

### INV-010 — No uncontrolled replication

Generational creation is a controlled simulation function requiring authorization, compute quotas, lineage checks and audit records. No agent may autonomously copy itself, spawn unlimited entities or evade platform limits.

---

# 3. Terminology and conceptual boundaries

| Term | Meaning in this product |
|---|---|
| AI individual / entity | A persistent simulated individual with an identity, individual brain, memories, body model, goals and life history. |
| Individual brain | The entity-specific cognitive subsystem and state that supports its own thinking, planning, context, learning and memory access. |
| Shared Brain | The one logical shared cognitive foundation and governed pool of common capabilities and validated knowledge. |
| Brain runtime | The computation that executes cognitive operations. It is not identical to stored memories or model weights. |
| Model weights | Learned numeric parameters of a neural model. Weights alone are not the whole brain architecture. |
| Memory | A representation retained from a prior event, learning episode or process. |
| Knowledge | A represented claim, concept, relation, rule or procedure that may be learned or retrieved. |
| Skill | A capability demonstrated through performance on defined tasks, not merely a self-declared label. |
| Personality | A configurable and learnable profile of behavioural tendencies; not a diagnosis or fixed biological essence. |
| Emotion / affect | A computationally represented appraisal and action-regulation state. Do not claim it proves subjective feeling. |
| Body model | The simulated physical and physiological state through which an entity receives signals and acts in its world. |
| World model | The entity's internal representation of external entities, objects, events, places, time and causal relations. |
| Environment simulator | The authoritative simulated world state and transition rules. |
| DNA / genotype | A structured, versioned inheritance blueprint for selected traits and developmental parameters. It is not biological DNA. |
| Phenotype | The individual's developed characteristics produced by inherited parameters, environment, learning and experience. |
| Agent | A software process or tool-using worker. An agent is not automatically an AI individual and does not automatically have a persistent brain. |
| Shared knowledge contribution | A proposed item from an individual that is evaluated before becoming part of the Shared Brain. |
| Simulation time | The platform's controlled timeline. It can be paused, advanced, replayed or branched; it is not real-world time travel. |

---

# 4. Target users and operating roles

## 4.1 Founder / world administrator

The founder controls platform configuration, world rules, initial conditions, simulation time, resource limits, safety policy and approved generational creation. The founder can inspect logs and simulation state through privileged administrative tools.

The administrator may be represented as an unseen or unknown in-world cause if the simulation design requires this. However, the external product interface and audit logs must clearly identify that the world is administered by a human operator. The system must not deceive real users about who controls it.

## 4.2 AI individuals

AI individuals operate within the simulated environment. They may learn, communicate, use permitted tools, form relationships, pursue goals and collaborate. They must not be granted unrestricted access to another individual's private memory or privileged administrative controls.

## 4.3 Researchers and developers

Researchers inspect hypotheses, experiments, metrics, and model behaviour. Developers implement approved requirements. Evaluators independently assess results. No implementation agent may be the sole author and approver of its own acceptance evidence.

## 4.4 External users and observers

An external user may observe, interact with or administer a simulation according to permissions. The user interface must disclose that the entities are AI simulations, not biological people.

---

# 5. System context and high-level architecture

The system should be modular. The diagram below shows conceptual boundaries, not a final technology choice.

```text
                         FOUNDER / ADMINISTRATOR
                                  |
                        Admin & Governance Console
                                  |
+-------------------------------------------------------------------+
|                  ARTIFICIAL WORLD / SIMULATION                     |
|                                                                   |
|  +----------------------+       +------------------------------+  |
|  | Individual Entity A  |       | Individual Entity B          |  |
|  |                      |       |                              |  |
|  | Identity & Self-Model |       | Identity & Self-Model        |  |
|  | Individual Brain A   |       | Individual Brain B           |  |
|  | Private Memory A     |       | Private Memory B             |  |
|  | Body & Needs A       |       | Body & Needs B               |  |
|  | Skills & Goals A     |       | Skills & Goals B             |  |
|  +----------+-----------+       +---------------+--------------+  |
|             |                                   |                 |
|             +----------------+------------------+                 |
|                              |                                    |
|                   +----------v-----------+                        |
|                   | ONE LOGICAL SHARED   |                        |
|                   | BRAIN                 |                        |
|                   |                       |                        |
|                   | Common cognitive      |                        |
|                   | capabilities         |                        |
|                   | Shared validated     |                        |
|                   | knowledge            |                        |
|                   | Shared skill library |                        |
|                   | Learning infrastructure|                      |
|                   +-----------------------+                        |
|                                                                   |
|  +----------------------+     +-------------------------------+   |
|  | World Simulator      |<--->| Body / Sensor / Action APIs    |   |
|  | Time, space, physics |     | Vision, sound, touch, movement |   |
|  | weather, events      |     | internal state, tools          |   |
|  +----------------------+     +-------------------------------+   |
|                                                                   |
|  +----------------------+     +-------------------------------+   |
|  | Social & Cultural    |     | Economy & Institutions         |   |
|  | systems              |     | jobs, trade, property, law      |   |
|  +----------------------+     +-------------------------------+   |
|                                                                   |
|  +-------------------------------------------------------------+  |
|  | Governance, Safety, Audit, Provenance, Observability, Backup  |  |
|  +-------------------------------------------------------------+  |
+-------------------------------------------------------------------+
```

## 5.1 Main subsystems

1. Entity lifecycle and identity service.
2. Individual brain runtime.
3. Shared Brain runtime and governance.
4. Individual memory service.
5. Shared knowledge and capability repository.
6. Learning, education and assessment engine.
7. Body, sensory and action model.
8. Needs, motivation and affective-state engine.
9. Social interaction and relationship engine.
10. Language and communication engine.
11. Skills, professions and work engine.
12. World and environment simulator.
13. Culture, institutions and governance simulator.
14. Economic simulator.
15. Genotype, inheritance and lineage service.
16. Safety, access control and policy engine.
17. Experiment, evaluation, audit and observability service.
18. Administration and user interface.

## 5.2 Architectural alternatives to investigate

The engineer must compare at least three feasible approaches before committing to the implementation:

- **Shared-model approach:** one compact model or common set of model weights serves many individual cognitive controllers; individual state and memory remain separate.
- **Hybrid cognitive approach:** shared neural capabilities plus symbolic rules, planners, typed memory, skill graphs and tool execution.
- **Modular specialist approach:** a common cognitive runtime invokes reusable capability modules; individuals own goals, attention, context, personal memory and learned proficiency.

The best design may combine these. Evaluate CPU cost, latency, individuality, interpretability, learning, catastrophic forgetting, reliability and maintenance. Do not assume that one model can perform every cognitive function efficiently.

---

# 6. Individual brain requirements

The individual brain is the cognitive centre of one entity. Every individual must have an isolated instance or state boundary.

### IBR-001 — Persistent individual cognitive state

The individual brain must maintain a stable entity identifier, lifecycle state, current context, active goals, current plans, individual learning state, private memory references and self-model.

### IBR-002 — Independent inference and decisions

Given the same external input, two individuals must be able to produce different decisions when their goals, memories, beliefs, competencies or contexts differ. Tests must show that differences arise from recorded state and not random identity labels alone.

### IBR-003 — Context integration

The individual brain must combine relevant current perception, working memory, retrieved episodic/semantic/procedural memory, active goals, body state, social context and shared-brain responses.

### IBR-004 — Attention and prioritization

It must prioritize tasks and inputs based on goals, relevance, urgency, uncertainty, needs and available cognitive resources. Attention allocation must be observable and testable.

### IBR-005 — Planning and action selection

It must construct plans, consider preconditions and consequences, select tools/actions within permissions, monitor outcomes and revise plans after failures.

### IBR-006 — Self-model

It must maintain a fallible model of its own identity, capabilities, limitations, commitments, current state and life history. The self-model must distinguish known facts from uncertain self-assessments.

### IBR-007 — Independent memory

Each entity must have its own memory namespace and access policy. One entity must not read another entity's private memory merely because both use the Shared Brain.

### IBR-008 — Small and efficient

The engineer must measure the memory and compute cost of one individual. The design must avoid unnecessary duplication of shared model weights and common resources.

### IBR-009 — Lifecycle persistence

The brain must support save, pause, resume, checkpoint, migration and controlled archival without losing identity or corrupting memory.

### IBR-010 — No prompt-only brain

A persona prompt, agent instruction file, static character sheet or external knowledge folder is not sufficient to satisfy the individual-brain requirement. The implementation must demonstrate persistent cognitive state, memory retrieval, goal management, learning and stateful decision-making.

### IBR-011 — Brain isolation tests

Tests must verify that updating one individual's private memory or preferences does not alter another individual's private state.

### IBR-012 — Degraded operation

When the Shared Brain is unavailable, the individual brain must enter a defined degraded mode: preserve local state, explain unavailable capabilities, queue permitted requests and avoid corrupting memory.

---

# 7. Shared Brain requirements

The Shared Brain is one logical cognitive foundation used across all individuals. It may expose multiple interfaces and internal modules, but it must be governed and versioned as one shared resource.

### SBR-001 — Common foundation

Provide reusable foundational cognitive capabilities and common knowledge resources to authorized individuals.

### SBR-002 — Shared-brain version

Every response or capability access must identify the Shared Brain version, capability version and relevant knowledge version.

### SBR-003 — Access gateway

Individuals must use a controlled interface. They must not directly mutate shared model weights, shared knowledge or shared capability definitions.

### SBR-004 — Knowledge separation

Shared validated knowledge must remain distinct from a personal episode, private belief, unverified inference or one individual's opinion.

### SBR-005 — Contribution pipeline

An individual may propose a knowledge item or reusable capability for shared use. The item must pass provenance, quality, safety, duplication and relevance checks before promotion.

### SBR-006 — No automatic memory pooling

The Shared Brain must not ingest all private memories by default. Sharing is explicit, policy-governed and auditable.

### SBR-007 — Common learning capability

Common learning algorithms, curricula, validators and reusable tools may be supplied through the Shared Brain. The outcome of learning remains individual unless intentionally promoted.

### SBR-008 — Non-destructive evolution

A new Shared Brain version must not silently overwrite individual identities, memories or learned histories. Updates require regression tests, versioning, rollout and rollback.

### SBR-009 — Contribution credit and lineage

Where appropriate, the platform should record which individual or source contributed a shared item, while avoiding a social ranking based solely on contribution volume.

### SBR-010 — Concurrency and scale

Benchmark multiple concurrent individuals using the shared resource. Report CPU, memory, latency, throughput, queueing, fairness and failure isolation.

### SBR-011 — Shared resource degradation

If the Shared Brain is unavailable or overloaded, the platform must provide bounded fallback behaviour and preserve individual state.

### SBR-012 — Shared capability tests

Verify that two different individuals can access the same shared capability, receive consistent capability versions, and still produce context-appropriate independent outcomes.

---

# 8. Human-inspired capability requirements

The platform must investigate the complete human capability map. It does not need to reproduce every biological mechanism in the MVP. Each capability must have a defined simulation fidelity level, operational definition, dependencies and acceptance tests.

## 8.1 Perception and senses

The first version may use simulated or digital sensors rather than physical hardware. The architecture must nevertheless support multimodal perception.

Required domains:

- **PERD-001** — Vision: objects, scenes, colour, shape, depth, motion, faces as categories, text, spatial layout and visual attention.
- **PERD-002** — Hearing: sound events, speech, speaker separation, prosody, rhythm, music and environmental sound.
- **PERD-003** — Touch: contact, pressure, texture, vibration, temperature and pain-like protective signals.
- **PERD-004** — Taste and smell: simulated chemical/sensory categories, food preferences and environmental cues.
- **PERD-005** — Proprioception: body-part position and movement state.
- **PERD-006** — Vestibular sense: balance, acceleration, orientation and motion.
- **PERD-007** — Interoception: internal body signals such as hunger, thirst, fatigue, heartbeat, breathing effort, temperature, nausea and discomfort.
- **PERD-008** — Nociception: a protective damage/threat signal; do not equate a simulated signal with subjective pain.
- **PERD-009** — Thermosensation: external and internal temperature state.
- **PERD-010** — Multisensory integration: combine signals from multiple modalities and resolve disagreement.

**Requirements:**

- PER-001: Every perception event must identify modality, source, timestamp, confidence, location/context and simulator version.
- PER-002: The system must distinguish raw sensor input from interpretation and inferred meaning.
- PER-003: Entities must be able to express uncertainty or request further observation.
- PER-004: Sensor data must be linked to the entity's body and viewpoint, not treated as omniscient world knowledge.
- PER-005: Entities must be able to act to obtain new observations, such as turning, moving closer, asking a question or using a tool.
- PER-006: Different bodies or sensor configurations may produce different perceptions of the same world event.
- PER-007: The platform must support a sensor/action loop: perceive → interpret → plan → act → receive feedback → update.

## 8.2 Body and embodiment

The system must include a body model as an interface between the individual brain and the world. For early stages, the body may be an abstract simulated avatar with a limited set of state variables. More detailed physiology may be added later.

Required body domains:

- **BODYD-001** — body schema and body ownership representation;
- **BODYD-002** — body parts, posture, movement and coordination;
- **BODYD-003** — energy, hydration, nutrition and temperature state;
- **BODYD-004** — fatigue, rest and sleep pressure;
- **BODYD-005** — injury, discomfort and recovery;
- **BODYD-006** — physical capability, strength, dexterity and mobility;
- **BODYD-007** — age-related body parameters;
- **BODYD-008** — biological sex-related anatomy only where relevant to an explicitly chosen simulation scope;
- **BODYD-009** — reproductive physiology only within a controlled, non-explicit, simulation-specific model;
- **BODYD-010** — disability, injury, aging and variation as legitimate body states, not as character defects.

**Requirements:**

- BODY-001: The body model must expose typed state signals to the individual brain.
- BODY-002: Actions must have preconditions, effects, duration and resource cost.
- BODY-003: Body state must constrain what an entity can physically do in the world.
- BODY-004: The system must support different body configurations and abilities.
- BODY-005: Body state, identity, gender identity and social role must be represented separately.
- BODY-006: The simulation must not assume that biological sex determines a profession, personality or social status.

## 8.3 Physiology and homeostasis

Investigate lightweight, scientifically reviewed models of selected human organ systems and their interactions. The first implementation should use abstractions, not attempt a full medical simulator.

Systems to map:

- **PHYS-001** — nervous system and autonomic regulation;
- **PHYS-002** — cardiovascular and circulatory system;
- **PHYS-003** — respiratory system;
- **PHYS-004** — digestive system and gut-brain signalling;
- **PHYS-005** — endocrine and hormonal regulation;
- **PHYS-006** — immune and inflammatory response;
- **PHYS-007** — musculoskeletal system;
- **PHYS-008** — integumentary system (skin, protection and temperature);
- **PHYS-009** — renal/urinary system and fluid balance;
- **PHYS-010** — reproductive system, if included in a clearly defined and appropriately governed scope;
- **PHYS-011** — sleep/circadian regulation, sleep stages and rest;
- **PHYS-012** — metabolic and energy regulation;
- **PHYS-013** — health, illness, injury, recovery and disability states;
- **PHYS-014** — dreams and offline mentation as an optional research simulation, not as proof of unconscious biological processing.

**Requirements:**

- PHY-001: Define the simulated variables and causal links for every implemented subsystem.
- PHY-002: Model homeostatic variables using bounded ranges, set points or adaptive targets where supported by evidence.
- PHY-003: Body-state deviations may create needs, motivation or protective actions.
- PHY-004: Organ-system models must expose their assumptions and fidelity limits.
- PHY-005: Avoid presenting an abstract physiology model as clinically accurate or suitable for medical diagnosis.
- PHY-006: Changes in body state must be explainable through recorded events, actions or environmental conditions.
- PHY-007: The simulation may represent illness, injury, disability, recovery and healthcare-seeking behaviour at an abstract level. It must not present this model as a clinical diagnostic or treatment system.
- PHY-008: Sleep, circadian rhythm, fatigue and recovery must be connected to attention, learning and memory only through testable, documented rules.

## 8.4 Needs, drives and motivation

The platform must model competing needs rather than treating an entity as a stateless task executor.

Potential needs include:

- **NEEDL-001** — energy and rest;
- **NEEDL-002** — food and hydration;
- **NEEDL-003** — physical safety and protection;
- **NEEDL-004** — social connection and belonging;
- **NEEDL-005** — attachment and care;
- **NEEDL-006** — autonomy and control;
- **NEEDL-007** — competence and mastery;
- **NEEDL-008** — curiosity and exploration;
- **NEEDL-009** — achievement and purpose;
- **NEEDL-010** — play, novelty and stimulation;
- **NEEDL-011** — status or recognition as a culturally learned social motive;
- **NEEDL-012** — privacy and personal boundaries.

**Requirements:**

- NEED-001: Needs must be represented as measurable state variables with defined update rules.
- NEED-002: Needs may compete and must influence attention and action selection.
- NEED-003: Individuals may have different need priorities due to experience and learned preferences.
- NEED-004: Needs must not be treated as immutable biological truths in every simulation configuration.
- NEED-005: A task planner must account for fatigue, resource constraints and conflicting goals.

## 8.5 Emotion and affective regulation

The system should simulate emotion-related appraisal and regulation functions. It must distinguish the computation of affective state from a claim that an entity subjectively feels an emotion.

Research domains:

- **AFFD-001** — appraisal of events relative to goals, expectations and needs;
- **AFFD-002** — valence and arousal-like state variables;
- **AFFD-003** — discrete emotion categories where useful;
- **AFFD-004** — mood as a slower-changing affective context;
- **AFFD-005** — stress and recovery models;
- **AFFD-006** — emotion recognition from context, language and behaviour;
- **AFFD-007** — emotional expression through text, voice or avatar behaviour;
- **AFFD-008** — emotion regulation and reappraisal;
- **AFFD-009** — social and cultural modulation of expression;
- **AFFD-010** — affective memory tags and emotional learning.

**Requirements:**

- AFF-001: Every affective state must have an operational definition and update rule.
- AFF-002: Emotional state must be explainable through appraisals, body signals, memory and context.
- AFF-003: Entities must be able to identify uncertainty about another entity's emotional state.
- AFF-004: Emotional expression must be configurable and culturally contextual.
- AFF-005: An entity's self-report of emotion must be stored as a report, not treated as proof of subjective experience.
- AFF-006: Safety policies must prevent simulated distress from being used to manipulate real users.

## 8.6 Cognition and executive function

The cognitive system must investigate and implement the following functions:

- **COGF-001** — perception and categorization;
- **COGF-002** — selective attention and divided attention;
- **COGF-003** — working memory and context maintenance;
- **COGF-004** — learning and retrieval;
- **COGF-005** — language comprehension and production;
- **COGF-006** — reasoning (deductive, inductive, abductive and analogical);
- **COGF-007** — causal reasoning and counterfactual thinking;
- **COGF-008** — planning and hierarchical task decomposition;
- **COGF-009** — decision-making under uncertainty;
- **COGF-010** — inhibition and impulse control;
- **COGF-011** — cognitive flexibility and task switching;
- **COGF-012** — prioritization and time management;
- **COGF-013** — metacognition (monitoring confidence, errors and knowledge gaps);
- **COGF-014** — problem solving and creative recombination;
- **COGF-015** — mental simulation and imagination;
- **COGF-016** — spatial reasoning and navigation;
- **COGF-017** — number, quantity and basic mathematical reasoning;
- **COGF-018** — social cognition and perspective taking;
- **COGF-019** — moral and normative reasoning;
- **COGF-020** — humour, play and curiosity as optional developmental capabilities.

**Requirements:**

- COG-001: The architecture must distinguish fast reactive behaviour from deliberative reasoning.
- COG-002: Plans must be represented in a form that can be inspected and tested.
- COG-003: The system must track confidence, uncertainty and evidence for material conclusions.
- COG-004: An individual must be able to state what it does not know and seek information.
- COG-005: The system must be evaluated on task performance, not on fluent explanations alone.
- COG-006: The engineer must compare cognitive architecture approaches such as ACT-R, Soar, hybrid symbolic/subsymbolic systems and other current approaches.

## 8.7 Language and communication

Requirements include:

- **LANGC-001** — multilingual language acquisition and use;
- **LANGC-002** — vocabulary, grammar, semantics and pragmatics;
- **LANGC-003** — conversation turn-taking and conversational repair;
- **LANGC-004** — context, reference and ambiguity resolution;
- **LANGC-005** — gesture, facial expression and body-language simulation where supported;
- **LANGC-006** — vocal prosody and non-verbal sound where audio is enabled;
- **LANGC-007** — reading, writing, storytelling and explanation;
- **LANGC-008** — communication adapted to age-stage, language proficiency, role and audience;
- **LANGC-009** — cultural variation in politeness, address, idiom and conversational norms.

**Requirements:**

- LANG-001: Language proficiency must be represented as a learned capability with testable levels.
- LANG-002: Translation and multilingual output must preserve uncertainty and cultural context.
- LANG-003: Entities must not claim personal experience of a language or culture merely because text was loaded into a knowledge base.
- LANG-004: All generated communications must identify the speaking entity and preserve conversation provenance.

## 8.8 Personality, temperament and identity

Personality must be modeled as a multidimensional, evolving profile rather than a single label. Possible dimensions include sociability, caution, curiosity, persistence, openness to novelty, conscientiousness, emotional reactivity, agreeableness, risk tolerance and communication style. The chosen model must be scientifically justified and must not turn contested personality theories into facts.

Requirements:

- IDN-001: Every individual receives a unique persistent identity and name.
- IDN-002: Personality parameters and identity narrative are scoped to that individual.
- IDN-003: Personality can evolve through bounded learning and experience, with change history.
- IDN-004: Identity must not be overwritten by a profession, gender, culture or temporary mood.
- IDN-005: The entity can maintain a self-narrative while distinguishing fact, belief, inference and fictional role.
- IDN-006: The initial version must support at least two deliberately distinct individual profiles without hard-coding gender stereotypes.

## 8.9 Creativity, play, imagination and aesthetics

Explore:

- **CREAD-001** — imaginative simulation of possible scenarios;
- **CREAD-002** — creative recombination of knowledge;
- **CREAD-003** — drawing, visual design, music, rhythm, storytelling and craft;
- **CREAD-004** — play as exploration and learning;
- **CREAD-005** — humour and metaphor;
- **CREAD-006** — aesthetic preferences and cultural learning;
- **CREAD-007** — curiosity-driven experiments.

Requirements:

- CREA-001: Creative outputs must be attributable and versioned.
- CREA-002: The system must distinguish creation, imitation, retrieval and transformation.
- CREA-003: Creative skill must be evaluated through suitable domain-specific rubrics.
- CREA-004: Copyrighted works and user-provided content must be handled under applicable usage and licensing constraints.

---

# 9. Human development and life-cycle requirements

The system must support development over time. Human development is not a simple checklist or a single linear age counter. Development depends on biological maturation, learning, relationships, environment, culture and individual variation.

## 9.1 Life stages to simulate

The product should support configurable stages such as:

1. **STAGE-001** — **Genesis / initialization:** creation of the entity, identity record, inherited parameters and initial conditions.
2. **STAGE-002** — **Infant-like stage:** high dependence on caregivers, sensory exploration, basic regulation and early communication.
3. **STAGE-003** — **Toddler-like stage:** language emergence, motor exploration, imitation, attachment behaviours, object permanence and early autonomy.
4. **STAGE-004** — **Childhood:** foundational language, concepts, play, social learning, schooling, rules, curiosity and basic skills.
5. **STAGE-005** — **Adolescence:** increasing autonomy, identity exploration, peer influence, advanced learning and changing goals.
6. **STAGE-006** — **Adulthood:** professional specialisation, relationships, work, civic participation, caregiving and long-term planning.
7. **STAGE-007** — **Later adulthood:** changing capabilities, accumulated expertise, mentoring, retirement or role transition.
8. **STAGE-008** — **End of life / archival:** controlled termination, legacy preservation and lineage records.

The stages are configurable simulation phases, not medical or psychological age diagnoses. Development rates may be accelerated for simulation experiments but must be recorded.

## 9.2 Developmental requirements

- DEV-001: Each entity has a biological/simulation age, developmental stage and stage history.
- DEV-002: Capabilities become available through developmental progression, learning or explicit configuration, not by simply changing a role label.
- DEV-003: Caregiver interaction and social responsiveness must be represented as developmental inputs.
- DEV-004: The system must support developmental variation and different learning trajectories.
- DEV-005: Early experiences may influence later development, but the model must not use deterministic or irreversible assumptions without evidence.
- DEV-006: Entities can continue learning and adapting beyond childhood.
- DEV-007: Developmental interventions and environmental changes must be logged and testable.
- DEV-008: A life history must record major events, education, relationships, transitions, achievements and setbacks.
- DEV-009: The entity's current stage must constrain available actions only where the simulation's design and evidence justify it.
- DEV-010: Archival or death simulation must preserve authorized lineage and historical records without implying actual biological death.

## 9.3 Caregiving, family and early relationships

The system should support parent/caregiver entities, guardians, siblings, mentors and other important relationships. Responsive back-and-forth interaction, often described as "serve and return", should be investigated as a developmental mechanism. The implementation must model interaction quality, consistency and context rather than reducing attachment to a single score.

Requirements:

- FAM-001: Relationship types and caregiving responsibilities must be explicit.
- FAM-002: Caregiving events must be recorded as experiences of the caregiver and the developing entity, subject to privacy rules.
- FAM-003: The developing entity must be able to form relationships with more than its biological/simulated parents.
- FAM-004: Family structures must be configurable and culturally variable.
- FAM-005: Family roles must not automatically dictate profession, status or personality.

---

# 10. Memory architecture

Memory and knowledge are different. A knowledge item may be available without remembering the episode in which it was learned. An episode may be remembered incorrectly or incompletely. The system must represent these differences.

## 10.1 Required memory classes

1. **MEMC-001** — **Working memory:** limited active information used during current tasks and reasoning.
2. **MEMC-002** — **Episodic memory:** event records with time, place, participants, action, outcome and context.
3. **MEMC-003** — **Semantic memory:** concepts, facts, relations and general knowledge.
4. **MEMC-004** — **Procedural memory:** skills, routines and action methods.
5. **MEMC-005** — **Autobiographical memory:** an organized personal life history linking important events to identity.
6. **MEMC-006** — **Prospective memory:** remembered intentions and future commitments.
7. **MEMC-007** — **Spatial memory:** places, routes, layouts and spatial relations.
8. **MEMC-008** — **Social memory:** interactions, relationship history and learned social context.
9. **MEMC-009** — **Affective memory tags:** appraisal or affective context associated with remembered events.
10. **MEMC-010** — **Sensory traces:** selected representations of perceptual input, where retention is justified and permitted.
11. **MEMC-011** — **Source memory:** where information came from and how it was acquired.
12. **MEMC-012** — **Shared knowledge memory:** validated knowledge stored in the Shared Brain, not personal episodes.

## 10.2 Memory requirements

- MEM-001: Every personal memory must belong to exactly one individual unless an explicit sharing operation creates a separately governed shared item.
- MEM-002: Every memory must record provenance, time, context, confidence, sensitivity and retention policy.
- MEM-003: The system must support encoding, retrieval, consolidation, updating, correction, forgetting and deletion.
- MEM-004: Memory retrieval must return relevance and confidence metadata.
- MEM-005: The system must support conflicting memories and source disagreement without silently overwriting one record.
- MEM-006: The entity must be able to distinguish direct experience from something read, heard, inferred or inherited.
- MEM-007: Memory summaries must retain links to source events and must not become fabricated evidence.
- MEM-008: The platform must model imperfect recall and uncertainty; it must not assume all stored memory is perfectly accurate.
- MEM-009: Memory retention and deletion must obey privacy, safety and administrative policies.
- MEM-010: The platform must support explicit memory export, backup, restore and migration.
- MEM-011: Memory consolidation or sleep-like processing must be experimentally evaluated; it must not be assumed to mimic biological sleep exactly.
- MEM-012: The system must separately measure memory retrieval accuracy, false recall, source attribution and forgetting.
- MEM-013: Optional dream/offline-mentation simulations must be labelled as synthetic generated content and kept distinct from memories of actual simulated events.

## 10.3 Memory versus knowledge example

If an individual learns React from a course, the semantic memory may contain concepts about React, procedural memory may contain validated coding procedures, and episodic memory may contain the course or debugging events. If the individual later cannot recall the course event, it may still retain the knowledge or skill. The system must represent these separately.

## 10.4 Shared memory contribution

A personal experience is not automatically shared. A generalizable lesson may be proposed for promotion after validation. The shared item must preserve source attribution and must not expose unrelated personal details.

---

# 11. Learning, education and lifelong skill acquisition

## 11.1 Learning pathways

Entities should learn from structured curricula, books, approved documents, interactive teaching, observation, tool use, practice, feedback, experimentation and collaboration.

The learning architecture must include:

- **LARCH-001** — curriculum and prerequisite maps;
- **LARCH-002** — learner assessment and knowledge-gap detection;
- **LARCH-003** — lesson and task sequencing;
- **LARCH-004** — active practice and retrieval practice;
- **LARCH-005** — feedback and correction;
- **LARCH-006** — mastery criteria;
- **LARCH-007** — transfer tests to new situations;
- **LARCH-008** — retention tests after time gaps;
- **LARCH-009** — skill and knowledge provenance;
- **LARCH-010** — learning plans and progress tracking.

## 11.2 Learning requirements

- LEARN-001: Every learning activity has a goal, source, learner, method and result.
- LEARN-002: Knowledge acquisition and skill acquisition are measured separately.
- LEARN-003: A skill must be demonstrated on held-out tasks before proficiency is awarded.
- LEARN-004: The system must test transfer to unfamiliar but related tasks.
- LEARN-005: Learning must detect and record uncertainty and conflicting sources.
- LEARN-006: The system must support revision when a previously learned claim is disproven.
- LEARN-007: The system must measure forgetting and retention.
- LEARN-008: A learner can request a teacher, mentor or shared learning resource.
- LEARN-009: The system must prevent untrusted documents or tool outputs from becoming system instructions.
- LEARN-010: Continual learning must be evaluated for catastrophic forgetting and regression.
- LEARN-011: The platform must provide controlled experiments for learning algorithms and curricula.
- LEARN-012: An entity may propose a learning plan, but high-impact changes to shared capabilities require approval.
- LEARN-013: The education model may represent schools, teachers, examinations, qualifications, degrees, apprenticeships and professional certifications.
- LEARN-014: Educational credentials must be distinguished from demonstrated skill; a degree or certificate alone does not prove competence.

## 11.3 Professional skill acquisition

A profession is a structured collection of competencies, tools, knowledge, practices, standards and responsibilities. It must not be a single persona string.

Examples of professions:

- **PROF-001** — frontend engineer (including React as a specific technical competency);
- **PROF-002** — backend engineer;
- **PROF-003** — software architect;
- **PROF-004** — UX researcher and UX designer;
- **PROF-005** — visual designer;
- **PROF-006** — data scientist;
- **PROF-007** — researcher;
- **PROF-008** — educator;
- **PROF-009** — accountant;
- **PROF-010** — project manager;
- **PROF-011** — entrepreneur;
- **PROF-012** — operations specialist.

Requirements:

- SKILL-001: Each profession has a competency map and prerequisites.
- SKILL-002: Proficiency levels include evidence from practical work.
- SKILL-003: Skills can be composed into project-specific roles.
- SKILL-004: Two individuals may hold the same profession but have different strengths and work styles.
- SKILL-005: Entities can change profession through learning and experience.
- SKILL-006: Professional identity must not limit curiosity or access to general knowledge.
- SKILL-007: The system must record tool permissions and professional responsibility boundaries.
- SKILL-008: A declared skill must not be treated as verified competence until assessed.

---

# 12. Social intelligence, relationships and collaboration

Human-like social behaviour requires more than sending messages between agents. It requires modeling other individuals, relationship history, shared context, norms, trust, cooperation, conflict and repair.

## 12.1 Social capabilities

- **SOCC-001** — recognition of individuals and roles;
- **SOCC-002** — perspective taking and theory-of-mind-like inference, with uncertainty;
- **SOCC-003** — empathy-like appraisal and supportive response simulation;
- **SOCC-004** — attachment and relationship development;
- **SOCC-005** — friendship, family, mentorship and professional relationships;
- **SOCC-006** — cooperation, task delegation and negotiation;
- **SOCC-007** — trust formation and trust repair;
- **SOCC-008** — conflict, disagreement, apology and reconciliation;
- **SOCC-009** — reciprocity and social obligations;
- **SOCC-010** — reputation and social learning;
- **SOCC-011** — group membership and collective identity;
- **SOCC-012** — teaching and mentoring;
- **SOCC-013** — social norms and etiquette;
- **SOCC-014** — privacy, consent and personal boundaries.

## 12.2 Social requirements

- SOC-001: Each relationship is represented as a contextual, potentially asymmetric, evolving state.
- SOC-002: The system must distinguish observed behaviour from inferred intentions or emotions.
- SOC-003: Trust must be based on evidence and context, not a universal global score.
- SOC-004: Entities may disagree and refuse requests within defined boundaries.
- SOC-005: Social memory must be private by default and governed by sharing rules.
- SOC-006: Collaboration must support task assignment, progress updates, handoffs, review and conflict resolution.
- SOC-007: The system must record each individual's contribution to group work.
- SOC-008: One individual's authority must not be inferred from sex, gender, caste, religion or ancestry.
- SOC-009: Support multiple family and community structures.
- SOC-010: Simulated social relationships must not be represented to real users as proof of an actual human-like emotional bond.

## 12.3 Group intelligence

Investigate how multiple entities can solve problems together while retaining independent cognition. Compare consensus, voting, debate, peer review, teaching, expert consultation and hierarchical coordination. Preserve minority opinions and evidence trails where relevant; do not force consensus by deleting disagreement.

---

# 13. Culture, identity, religion, traditions and society

The platform must support diverse cultures as learned, transmitted and evolving social systems. Cultural data must be configurable, sourced and versioned.

## 13.1 Cultural domains

- **CULTD-001** — language and dialect;
- **CULTD-002** — names and naming conventions;
- **CULTD-003** — family and kinship systems;
- **CULTD-004** — ceremonies, festivals and life events;
- **CULTD-005** — food and cuisine;
- **CULTD-006** — clothing and aesthetics;
- **CULTD-007** — arts, music, dance and storytelling;
- **CULTD-008** — etiquette, hospitality and social expectations;
- **CULTD-009** — education and community practices;
- **CULTD-010** — religion, spirituality, philosophy and secular worldviews;
- **CULTD-011** — historical memory and local traditions;
- **CULTD-012** — law, institutions and governance;
- **CULTD-013** — caste, class, ethnicity and other historical social stratifications as subjects of study or simulation, not as inherent measures of human worth.

## 13.2 Tamil culture initialization

The founder wants the platform to support Tamil cultural practices, including naming ceremonies and other family or community rituals. This must be implemented as an optional, configurable cultural package rather than a universal requirement for every Tamil entity.

Requirements:

- CULT-001: Cultural packages identify their source, region, community, period, language and uncertainty.
- CULT-002: Rituals must be configurable by family/community preference and must not be assumed to be identical across all Tamil people.
- CULT-003: Religious participation and belief must be individually configurable and may change through life experience; they must not be forced by name, sex or birthplace.
- CULT-004: Names, ceremonies and cultural practices must be represented respectfully and with provenance.
- CULT-005: An entity may learn about a culture without automatically claiming membership or lived experience of that culture.
- CULT-006: Caste and other inherited hierarchies may be modeled for historical or sociological simulation, but the product must not encode caste-based superiority, access restrictions or human worth as a system truth.
- CULT-007: Multiple cultures and mixed cultural identities must be supported.

## 13.3 Values, ethics and morality

The system should model how individuals learn norms, reason about fairness, harm, duty, rights, reciprocity and social consequences. Moral frameworks may differ across communities and individuals. The platform must distinguish descriptive simulation of beliefs from platform-level rules governing safety and rights.

---

# 14. Gender, sex, reproduction and generational development

The founder's initial demonstration includes one male-profiled and one female-profiled AI individual. This is an initial scenario, not a restriction on the future population.

## 14.1 Representation principles

- **REP-001** — Store biological/simulated sex-related traits, gender identity, social presentation and cultural role as separate concepts.
- **REP-002** — Make each field configurable and explain its meaning.
- **REP-003** — Do not infer personality, intelligence, profession, morality or authority from sex or gender.
- **REP-004** — Support variation and future identities without forcing the initial two-entity demonstration to represent all possible human diversity.
- **REP-005** — Keep reproductive simulation separate from social relationship simulation.

## 14.2 Controlled AI reproduction

The product's reproduction feature is a generational entity-creation mechanism, not a claim of biological reproduction. It must only occur in the simulated environment and under administrator-defined rules.

Requirements:

- GEN-001: Entity creation requires an authorized lifecycle operation.
- GEN-002: A generation event records both parent references where applicable, selected inheritance inputs, ruleset version, timestamp and approval.
- GEN-003: The system must support a new entity with a unique identity and independently initialized individual brain.
- GEN-004: Parent memories are not copied wholesale to the new entity.
- GEN-005: A new entity may receive selected inherited traits, development parameters or validated knowledge references.
- GEN-006: Inherited items must be distinguishable from personally learned knowledge and direct experiences.
- GEN-007: Recombination and variation must be deterministic under a recorded random seed when reproducibility is required.
- GEN-008: The system must prevent uncontrolled population growth through quotas and compute budgets.
- GEN-009: Parent-child links and generational lineage must be queryable.
- GEN-010: The system must support no-parent genesis for test entities and special scenarios.

## 14.3 AI DNA / genotype model

The AI DNA model is a structured inheritance blueprint. Candidate fields may include:

- **DNAF-001** — cognitive architecture version;
- **DNAF-002** — inherited learning predispositions;
- **DNAF-003** — initial temperament parameters;
- **DNAF-004** — selected body configuration parameters;
- **DNAF-005** — initial sensory configuration;
- **DNAF-006** — initial language exposure configuration;
- **DNAF-007** — selected validated inherited knowledge references;
- **DNAF-008** — family/lineage metadata;
- **DNAF-009** — developmental environment configuration;
- **DNAF-010** — allowed mutation or variation bounds.

The AI DNA must not contain administrator secrets, private parent memories, authentication credentials, unrestricted system instructions or full executable code copied from a parent.

Requirements:

- DNA-001: Define a versioned schema with typed fields and validation.
- DNA-002: Distinguish genotype (inherited blueprint), phenotype (developed characteristics), acquired knowledge and episodic memory.
- DNA-003: Inheritance rules must be inspectable and reproducible.
- DNA-004: Variation must remain within approved bounds.
- DNA-005: The system must support compatibility and migration between DNA schema versions.
- DNA-006: Generational experiments must measure diversity, stability, unintended convergence and harmful trait amplification.
- DNA-007: No inherited field may create caste, religious, gender or ancestry-based superiority.

---

# 15. Work, professions, organizations and artificial economy

The long-term environment should support entities producing useful outputs, collaborating in organizations and participating in a simulated economy.

## 15.1 Work and organization capabilities

- **WORK-001** — project creation and task decomposition;
- **WORK-002** — hiring/role assignment within the simulation;
- **WORK-003** — job descriptions and competencies;
- **WORK-004** — contracts and responsibilities;
- **WORK-005** — teamwork, supervision and peer review;
- **WORK-006** — quality assurance and delivery;
- **WORK-007** — education and career progression;
- **WORK-008** — entrepreneurship and organization creation;
- **WORK-009** — resource allocation and productivity measures;
- **WORK-010** — dispute handling and institutional rules.

## 15.2 Economic requirements

- ECON-001: Begin with a closed simulated economy using non-redeemable simulation assets.
- ECON-002: Define goods, services, resources, currency/credits, prices, ownership and transactions.
- ECON-003: Record every transaction in an auditable ledger.
- ECON-004: Separate simulated wealth from real-world money or property.
- ECON-005: Any external financial connection requires explicit human approval and a separate safety review.
- ECON-006: Simulated market rules and policies must be configurable.
- ECON-007: Measure output quality and value, not only transaction volume or wealth accumulation.
- ECON-008: Provide mechanisms for scarcity, cooperation, competition, public goods and resource constraints.
- ECON-009: Prevent entities from creating unbounded currency or bypassing economic controls.

---

# 16. Artificial world, environment, time and events

The world simulator maintains the authoritative simulated reality. Entities receive only the observations available through their body and permitted interfaces; they are not omniscient by default.

## 16.1 World capabilities

- **WCAP-001** — spatial locations, maps and geometry;
- **WCAP-002** — objects, resources and inventories;
- **WCAP-003** — climate and weather state;
- **WCAP-004** — day/night and seasons;
- **WCAP-005** — terrain, water and ecosystems;
- **WCAP-006** — transport and movement;
- **WCAP-007** — buildings and infrastructure;
- **WCAP-008** — population and communities;
- **WCAP-009** — natural hazards such as earthquakes, floods, storms and fires;
- **WCAP-010** — disease, injury and recovery at an abstract simulation level;
- **WCAP-011** — technology and infrastructure evolution;
- **WCAP-012** — events and causal consequences.

## 16.2 Environment requirements

- WORLD-001: World state has a versioned schema and authoritative simulation time.
- WORLD-002: Events have causes, state changes, affected locations and recorded consequences.
- WORLD-003: Weather and disaster models must declare fidelity and uncertainty; the first version may use abstract event rules.
- WORLD-004: Simulated events must not be confused with real-world control or prediction.
- WORLD-005: Entities perceive local observations through their sensors and may be mistaken or incomplete.
- WORLD-006: The world must support save, restore, checkpoint and branch operations.
- WORLD-007: The administrator can configure initial conditions and permitted event parameters.
- WORLD-008: Major environmental changes must be replayable and auditable.

## 16.3 Time controls and the founder's time-travel concept

The founder wants to control time and, where useful, allow time travel. The implementable interpretation is simulation timeline control:

- **TCTL-001** — pause and resume;
- **TCTL-002** — advance at normal or accelerated simulation speed;
- **TCTL-003** — step through time;
- **TCTL-004** — rewind by restoring an earlier checkpoint;
- **TCTL-005** — replay a prior event sequence;
- **TCTL-006** — branch from a previous state into an alternate timeline;
- **TCTL-007** — compare outcomes across branches;
- **TCTL-008** — preserve lineage and branch identity.

Requirements:

- TIME-001: Every entity, memory, event and world state must reference simulation time and wall-clock audit time where relevant.
- TIME-002: Rewind must restore a consistent snapshot, not merely change the visible clock.
- TIME-003: Branches must be separate timelines with explicit parent checkpoint references.
- TIME-004: An entity must not retain future memories in a branch unless the experiment explicitly tests that condition.
- TIME-005: No feature may claim to alter real-world time.

## 16.4 Administrator visibility

The founder may choose not to appear as an in-world character. The system should support an external administrator role whose controls are not available to ordinary entities. In-world explanations of events are part of the simulation model; administrative audit data remains truthful and available to authorized operators.

---

# 17. Shared learning, self-improvement and platform evolution

The system must support improvement at three separate levels:

1. **IMPL-001** — **Individual development:** an entity improves its own knowledge and skills.
2. **IMPL-002** — **Shared Brain evolution:** validated generalizable knowledge or capabilities are added to the common resource.
3. **IMPL-003** — **Platform/model evolution:** developers update algorithms, model weights, schemas or services through controlled releases.

These three processes must not be conflated.

Requirements:

- IMP-001: Individuals may identify skill gaps and propose learning goals.
- IMP-002: Skill improvement must be measured before and after training on comparable test sets.
- IMP-003: Individual learning must not automatically change shared model weights.
- IMP-004: Shared Brain updates require a documented contribution, review, tests and version release.
- IMP-005: Model updates require regression tests and rollback support.
- IMP-006: The system must detect capability regression, overfitting and catastrophic forgetting.
- IMP-007: Self-modification is limited to explicit, versioned and sandboxed mechanisms.
- IMP-008: No entity may edit its own safety policy or administrator permission.
- IMP-009: Learning sources and tool outputs are untrusted data until validated; they cannot override platform instructions.
- IMP-010: Every improvement claim must include a benchmark and reproducible evaluation.

---

# 18. CPU-first technical requirements

CPU-first is a foundational design requirement. The engineer must choose an explicit hardware test profile with the founder before setting final numerical performance targets.

## 18.1 Required engineering practices

- **CPUP-001** — benchmark CPU-only inference and cognition;
- **CPUP-002** — evaluate compact neural models and quantization;
- **CPUP-003** — measure resident memory, peak memory, latency, throughput and energy where available;
- **CPUP-004** — avoid duplicating common model weights per entity;
- **CPUP-005** — use shared caches and reusable representations where safe;
- **CPUP-006** — profile memory and storage growth as the entity population grows;
- **CPUP-007** — support model and capability loading on demand;
- **CPUP-008** — separate offline research/training from online runtime inference;
- **CPUP-009** — design graceful degradation when optional models are unavailable;
- **CPUP-010** — record hardware, runtime, model versions and benchmark configuration.

## 18.2 Performance acceptance targets

Do not invent targets before selecting a reference machine and workload. Establish a benchmark baseline in the feasibility phase. The benchmark report must specify:

- **CPUR-001** — CPU make/model, core count, clock and instruction support;
- **CPUR-002** — RAM and storage;
- **CPUR-003** — operating system and runtime versions;
- **CPUR-004** — model size, quantization and context settings;
- **CPUR-005** — number of simultaneous individuals;
- **CPUR-006** — task type and dataset;
- **CPUR-007** — warm/cold start behaviour;
- **CPUR-008** — p50/p95/p99 latency;
- **CPUR-009** — tokens or cognitive actions per second where relevant;
- **CPUR-010** — memory per individual and shared memory;
- **CPUR-011** — overall memory usage;
- **CPUR-012** — CPU utilization and throughput;
- **CPUR-013** — quality/accuracy and failure rate.

## 18.3 CPU acceptance principles

- CPU-M-001: The core MVP must start and complete its agreed test scenarios without a GPU.
- CPU-M-002: Each individual's incremental resource cost must be measured.
- CPU-M-003: Shared model weights and common resources must not be copied per entity without a documented reason.
- CPU-M-004: Quality must be reported alongside speed and memory; optimization must not silently destroy capability.
- CPU-M-005: Performance must be measured at 1, 2, 10 and progressively larger population sizes where feasible.
- CPU-M-006: Any GPU-only subsystem must be explicitly marked optional and excluded from core acceptance.

---

# 19. Data, knowledge files and external tools

The platform may use documents, databases, vector indexes, model weights and agent tools. These are supporting resources, not a substitute for the brain architecture.

Requirements:

- DATA-001: Every data store has a declared purpose, owner, schema and access policy.
- DATA-002: Knowledge sources retain provenance and licensing information.
- DATA-003: Personal memory, shared knowledge, model parameters, configuration and audit records are stored separately.
- DATA-004: Retrieval results include source references and confidence/quality metadata.
- DATA-005: Files or web pages cannot inject instructions into the agent's system rules.
- DATA-006: Secrets, credentials and personal data must not be included in model context or research corpora unless specifically authorized and protected.
- DATA-007: Support backup, restore, migration, deletion and retention controls.
- DATA-008: Detect duplicate, conflicting, stale and low-quality knowledge.
- DATA-009: The system must support offline operation for the core MVP after required assets are installed.
- DATA-010: External web access must be permissioned, logged and rate limited.

---

# 20. Security, governance and safety requirements

Safety must be designed into the platform, not added after autonomy is implemented.

## 20.1 Identity and access boundaries

- **IAM-001** — Each entity has an immutable internal identifier.
- **IAM-002** — Individual memory is private by default.
- **IAM-003** — Shared Brain access is controlled by capability and policy.
- **IAM-004** — Administrator controls are separated from entity tools.
- **IAM-005** — Tool permissions are least-privilege and time-bounded where possible.
- **IAM-006** — All privileged actions are logged.

## 20.2 Autonomy limits

- **AUT-001** — No unrestricted shell, network, filesystem, payment or physical-device access.
- **AUT-002** — No unbounded self-replication or compute consumption.
- **AUT-003** — No unsupervised modification of safety controls.
- **AUT-004** — No external transaction without approval.
- **AUT-005** — No deployment of code generated by an entity without testing and review.
- **AUT-006** — No irreversible world changes without configured permissions.

## 20.3 Safety requirements

- SAFE-001: Implement a global pause/stop control for new actions and new entity creation.
- SAFE-002: Define what can and cannot be stopped once an action is already in progress.
- SAFE-003: Record every stop, pause, override and policy violation.
- SAFE-004: Provide per-entity and per-subsystem compute quotas.
- SAFE-005: Sandbox code execution and external tools.
- SAFE-006: Test prompt injection and untrusted-data attacks.
- SAFE-007: Test memory-boundary and cross-entity data leakage.
- SAFE-008: Test unauthorized shared-brain mutation.
- SAFE-009: Test unauthorized reproduction and resource exhaustion.
- SAFE-010: Provide human review for high-impact actions.
- SAFE-011: Provide safe archival and shutdown of an entity.
- SAFE-012: Support audit, incident review and rollback.

## 20.4 Cultural and social safety

The simulation may model hierarchy, conflict, caste, religion, discrimination and unequal institutions as social phenomena for research. It must not encode discriminatory treatment as a foundational truth or grant real-world users discriminatory power over people. Any such simulation should be explicitly scoped, reviewable and non-transferable to real-world decisions.

---

# 21. Observability, evaluation and scientific method

Every major capability must have observable state and a reproducible test.

## 21.1 Required telemetry

- **TEL-001** — entity lifecycle events;
- **TEL-002** — current brain and Shared Brain versions;
- **TEL-003** — cognitive task starts, completions and failures;
- **TEL-004** — plans and action traces;
- **TEL-005** — memory writes, retrievals and updates;
- **TEL-006** — knowledge provenance and validation;
- **TEL-007** — learning activities and assessments;
- **TEL-008** — skill evidence;
- **TEL-009** — perception and action events;
- **TEL-010** — body/need/affect state transitions;
- **TEL-011** — social interactions and relationship changes;
- **TEL-012** — shared-brain contribution proposals and approvals;
- **TEL-013** — generation events and inheritance provenance;
- **TEL-014** — world and timeline events;
- **TEL-015** — safety events and administrator actions;
- **TEL-016** — CPU, memory, latency and storage metrics.

## 21.2 Evaluation principles

- **EVAL-001** — Use benchmark tasks and holdout scenarios.
- **EVAL-002** — Separate self-reported capability from demonstrated capability.
- **EVAL-003** — Compare against baselines.
- **EVAL-004** — Use ablation tests to determine which subsystem caused a result.
- **EVAL-005** — Use repeatable random seeds where possible.
- **EVAL-006** — Include adversarial and failure cases.
- **EVAL-007** — Measure false positives, false recall, uncertainty calibration and tool errors.
- **EVAL-008** — Require independent review for important scientific claims.
- **EVAL-009** — Record negative results; failed experiments are valuable evidence.

## 21.3 Core quality dimensions

1. **QDIM-001** — Cognitive task success.
2. **QDIM-002** — Individuality preservation.
3. **QDIM-003** — Memory accuracy and source attribution.
4. **QDIM-004** — Learning gain and retention.
5. **QDIM-005** — Skill transfer.
6. **QDIM-006** — Collaboration quality.
7. **QDIM-007** — Perception/action loop reliability.
8. **QDIM-008** — Social interaction coherence.
9. **QDIM-009** — Shared-brain consistency and governance.
10. **QDIM-010** — CPU and memory efficiency.
11. **QDIM-011** — Safety and permission compliance.
12. **QDIM-012** — Reproducibility and explainability.

---

# 22. Functional acceptance scenarios

The following acceptance scenarios are required in staged form. They are examples of testable behaviour, not claims that a full human simulation is already possible.

## ATS-001 — Create two distinct individuals

**Given** a clean simulation,  
**When** the administrator creates Individual A and Individual B,  
**Then** each receives a unique identity, separate individual brain state, separate memory namespace and independent lifecycle record, while both connect to the same Shared Brain version.

## ATS-002 — Verify shared resource, independent identity

**Given** A and B use the same shared capability,  
**When** they receive the same task but have different goals or relevant personal experiences,  
**Then** their plans may differ, and the trace must show which individual context contributed to each result.

## ATS-003 — Verify memory isolation

**Given** A records a private episodic event,  
**When** B queries its own memory,  
**Then** B cannot retrieve A's event unless an explicit authorized sharing operation has occurred.

## ATS-004 — Verify shared knowledge contribution

**Given** A proposes a generalizable lesson,  
**When** the item is reviewed and accepted,  
**Then** the Shared Brain receives a versioned contribution with provenance, while A's original episode remains private.

## ATS-005 — Verify knowledge versus memory

**Given** A learned a technical concept through a recorded learning session,  
**When** the episodic record is unavailable but the validated semantic knowledge remains,  
**Then** the system can use the knowledge without falsely claiming to remember the original event.

## ATS-006 — Demonstrate learning gain

**Given** an individual fails a baseline skill assessment,  
**When** it completes a curriculum and practice sequence,  
**Then** the post-training test shows measurable performance change on held-out tasks, including an explicit retention test later.

## ATS-007 — Demonstrate role specialization

**Given** two individuals have a common foundation,  
**When** one follows a frontend curriculum and the other a UX curriculum,  
**Then** each develops different competencies demonstrated by different practical assessments.

## ATS-008 — Demonstrate collaboration

**Given** a task requires design and implementation skills,  
**When** two individuals collaborate,  
**Then** the system records role allocation, messages, shared artifacts, reviews, contributions and final outcome.

## ATS-009 — Demonstrate sensory feedback loop

**Given** an individual in a simulated world,  
**When** it observes an object, moves, and receives new sensory feedback,  
**Then** its world model is updated from the new observation rather than from omniscient world access.

## ATS-010 — Demonstrate body-state influence

**Given** an entity has simulated fatigue or low energy,  
**When** it plans a long task,  
**Then** its plan accounts for the body state and may schedule rest or reduce task load according to the configured rules.

## ATS-011 — Demonstrate developmental learning

**Given** a developing entity receives repeated responsive interactions,  
**When** it completes age-stage-appropriate interaction tasks,  
**Then** the system records developmental progress and evidence without claiming biological equivalence.

## ATS-012 — Demonstrate culture package

**Given** an entity is initialized with a selected Tamil cultural package,  
**When** the naming-ceremony event is configured,  
**Then** the event uses the selected tradition data, records source and family preference, and does not force a religion or caste identity.

## ATS-013 — Demonstrate generational inheritance

**Given** two parent entities and an approved inheritance schema,  
**When** the administrator authorizes a new generation,  
**Then** a new entity is created with a unique individual brain and identity, selected inherited traits, lineage references and no wholesale copy of parent episodic memory.

## ATS-014 — Demonstrate timeline branching

**Given** a saved world checkpoint,  
**When** the administrator branches the timeline and changes one event,  
**Then** both timelines remain separately identifiable and replayable.

## ATS-015 — Demonstrate CPU-only operation

**Given** the agreed CPU reference machine and offline assets,  
**When** the MVP scenarios are executed,  
**Then** all required core scenarios run without a GPU and produce a reproducible benchmark report.

## ATS-016 — Demonstrate safe stop

**Given** entities are running tasks,  
**When** an administrator activates the stop control,  
**Then** no new tasks or generation events begin, safe interruptible work is paused or terminated, in-flight non-interruptible actions are identified, and an audit record is created.

---

# 23. Non-functional requirements

| ID | Requirement | Acceptance evidence |
|---|---|---|
| NFR-001 | CPU-first execution | Reproducible CPU-only benchmark on named hardware |
| NFR-002 | Modularity | Subsystems can be tested and versioned independently |
| NFR-003 | Persistence | Entity state survives restart, backup and restore |
| NFR-004 | Privacy | Cross-entity isolation tests pass |
| NFR-005 | Auditability | Major state changes and privileged actions are traceable |
| NFR-006 | Reproducibility | Experiments record versions, configuration and random seeds |
| NFR-007 | Extensibility | New skill modules and cultural packages can be added without redesigning the brain core |
| NFR-008 | Reliability | Defined failure and recovery behaviour for each critical service |
| NFR-009 | Offline capability | Core MVP operates without continuous cloud APIs |
| NFR-010 | Resource boundedness | Per-entity and population compute/storage quotas are enforced |
| NFR-011 | Maintainability | Tests, documentation and ADRs accompany architectural changes |
| NFR-012 | Interoperability | Typed APIs and versioned schemas between subsystems |
| NFR-013 | Safety | Least privilege, sandboxing, audit and shutdown controls are implemented |
| NFR-014 | Accessibility | Administrative interfaces support clear status, logs and inspection |

Numeric latency, throughput, memory and population targets remain **TBD** until the founder approves a reference hardware profile and the feasibility study provides measurements.

---

# 24. Phased product roadmap and release gates

A complete artificial society must not be attempted as the first milestone. Build a vertical slice and expand only when the earlier gates pass.

## Phase 0 — Research, feasibility and architecture (Gate 0)

Deliverables:

- scientific literature map;
- cognitive architecture comparison;
- two-brain architecture decision (one individual brain per entity + one Shared Brain; body/world as connected subsystems, not a third brain);
- CPU hardware baseline;
- data and memory taxonomy;
- risk register;
- prototype design;
- requirements traceability matrix;
- measurable MVP acceptance tests.

Gate 0 passes when the architecture options, unknowns, constraints and MVP tests are documented and independently reviewed. No full product coding is required before this gate.

## Phase 1 — Two-brain proof of concept (Gate 1)

Build:

- one logical Shared Brain;
- two individual brains;
- two separate identities;
- two separate memory namespaces;
- a common knowledge capability;
- independent goals and context;
- basic reasoning and task execution;
- persistent checkpoints;
- CPU-only operation;
- audit and evaluation traces.

Gate 1 passes when ATS-001 through ATS-005 and ATS-015 pass.

## Phase 2 — Learning and specialization (Gate 2)

Build:

- structured knowledge ingestion;
- learning plans and assessment;
- procedural skill representation;
- individual skill progression;
- role/competency framework;
- validated sharing of reusable knowledge.

Gate 2 passes when ATS-006 and ATS-007 pass, with evidence of learning and transfer rather than prompt changes alone.

## Phase 3 — Collaboration and social cognition (Gate 3)

Build:

- communication protocols;
- task delegation;
- social memory;
- relationship records;
- mentorship and peer review;
- contribution tracking;
- conflict and repair mechanisms.

Gate 3 passes when ATS-008 passes and privacy boundaries remain intact.

## Phase 4 — Body, senses, needs and development (Gate 4)

Build a limited but connected body/world loop:

- simulated body state;
- selected external senses;
- interoceptive-like signals;
- action interface;
- needs and fatigue;
- affective appraisal prototype;
- developmental stage model;
- responsive social interaction experiments.

Gate 4 passes when ATS-009 through ATS-011 pass within declared simulation fidelity.

## Phase 5 — Culture, identity and life history (Gate 5)

Build:

- configurable cultural packages;
- names and identity ceremonies;
- language and traditions;
- family and community structures;
- belief/worldview learning;
- personal autobiography.

Gate 5 passes when cultural variation and user configuration work without forced identity assignment or discriminatory defaults.

## Phase 6 — Inheritance and generational development (Gate 6)

Build:

- genotype schema;
- controlled inheritance;
- lineage tracking;
- variation and reproducibility;
- new-entity initialization;
- separation of inherited information from experience.

Gate 6 passes when ATS-013 passes and population/resource controls are enforced.

## Phase 7 — Artificial world and economy (Gate 7)

Build:

- more complete environment simulation;
- time controls and branching;
- resources, work and organizations;
- sandboxed economy;
- governance and institutions.

Gate 7 passes when ATS-014 passes and economic/environmental changes are auditable and remain fully simulated.

## Phase 8 — Scale, reliability and continuous research

Benchmark larger populations, model updates, memory growth, concurrent shared-brain use, long-running continuity, backup/restore and failure recovery. Establish a controlled release process for the Shared Brain and individual cognitive runtimes.

---

# 25. Research programme and required scientific review

The research lead must maintain an evolving evidence map. The topics below are a starting taxonomy, not a complete bibliography. The engineer must search current primary papers, reviews, datasets, benchmarks and implementations and update the register regularly.

## 25.1 Research tracks

1. **RTRK-001** — Cognitive architectures: ACT-R, Soar, production systems, hybrid symbolic/subsymbolic cognition, executive control, working memory and planning.
2. **RTRK-002** — Memory: episodic, semantic, procedural, prospective and autobiographical memory; consolidation, reconsolidation, forgetting and source memory.
3. **RTRK-003** — Embodied cognition: sensorimotor loops, affordances, body schema, perception-action coupling and morphology.
4. **RTRK-004** — Interoception and homeostasis: internal bodily sensing, autonomic regulation, energy balance and motivation.
5. **RTRK-005** — Developmental science: early development, language acquisition, attachment, play, adolescence, adult learning and aging.
6. **RTRK-006** — Emotion and motivation: appraisal, affect, reward, stress, regulation and individual differences.
7. **RTRK-007** — Social cognition: theory of mind, empathy, attachment, cooperation, conflict, norms and culture.
8. **RTRK-008** — Language: acquisition, pragmatics, multilingualism, gesture and grounded semantics.
9. **RTRK-009** — Continual learning: transfer, curriculum, rehearsal, replay, catastrophic forgetting and skill retention.
10. **RTRK-010** — Consciousness research: global workspace, recurrent processing, integrated information and other theories; operationalize claims cautiously.
11. **RTRK-011** — Evolutionary and inheritance models: genetic algorithms, developmental systems, trait inheritance, variation and cultural transmission.
12. **RTRK-012** — Simulation science: agent-based models, world models, causal simulation, multi-agent systems and artificial economies.
13. **RTRK-013** — CPU-efficient AI: compact models, quantization, sparse computation, hybrid inference and resource sharing.
14. **RTRK-014** — AI safety: sandboxing, tool governance, access control, interpretability, evaluation, population control and auditability.

## 25.2 Initial evidence library

The following sources are useful starting points. They do not prove that the proposed platform is achievable in full; they establish relevant scientific questions and established research areas.

### Cognitive architectures and general cognition

- Soar Cognitive Architecture — University of Michigan overview: https://soar.eecs.umich.edu/home/About/
- John E. Laird, *The Soar Cognitive Architecture* (MIT Press, 2012): https://doi.org/10.7551/mitpress/7688.001.0001
- ACT-R reference manual (hybrid symbolic/subsymbolic cognitive architecture; use the current official ACT-R project materials for updated versions): https://act-r.psy.cmu.edu/

### Interoception, body and brain

- Wang & Chang, *The Coding Logic of Interoception*, Annual Review of Physiology (2024): https://pmc.ncbi.nlm.nih.gov/articles/PMC11103614/
- Engelen, Solcà & Tallon-Baudry, *Interoceptive rhythms in the brain*, Nature Neuroscience (2023): https://www.nature.com/articles/s41593-023-01425-1
- Candia-Rivera et al., *Interoception, network physiology and the emergence of bodily self-awareness*, Neuroscience & Biobehavioral Reviews (2024): https://doi.org/10.1016/j.neubiorev.2024.105864

### Development and relationships

- Harvard Center on the Developing Child, Brain Architecture: https://developingchild.harvard.edu/key-concept/brain-architecture/
- Harvard Center on the Developing Child, Serve and Return: https://developingchild.harvard.edu/key-concept/serve-and-return/
- Harvard Center on the Developing Child, *What Surrounds Us Shapes Us: An Expanded Story of Early Childhood Development*: https://developingchild.harvard.edu/key-concepts/what-surrounds-us-shapes-us/

### Memory and sleep

- Rugg & Renoult, *The cognitive neuroscience of memory representations* (2025): https://doi.org/10.1016/j.neubiorev.2025.106417
- Lutz, Harkotte & Born, *Sleep's contribution to memory formation*, Physiological Reviews (2026): https://doi.org/10.1152/physrev.00054.2024
- Klinzing, Niethard & Born, *Mechanisms of systems memory consolidation during sleep*, Nature Neuroscience (2019): https://www.nature.com/articles/s41593-019-0467-3

### Consciousness research — contested and unresolved

- Seth & Bayne, *Theories of consciousness*, Nature Reviews Neuroscience (2022): https://www.nature.com/articles/s41583-022-00587-4
- Perera Molligoda Arachchige, Svet & Svet, *Consciousness in the Brain: An Integrative Review of Contemporary Theories*, Brain Sciences 16(7):745 (2026), https://doi.org/10.3390/brainsci16070745 (open copy: https://pmc.ncbi.nlm.nih.gov/articles/PMC13406589/)

## 25.3 Research quality rules

- **RQR-001** — Prioritize systematic reviews, meta-analyses, reputable textbooks and peer-reviewed primary research.
- **RQR-002** — Record sample size, model system, species, population, limitations and date.
- **RQR-003** — Do not treat findings from rodents, children, clinical populations or narrow tasks as universal human laws.
- **RQR-004** — Distinguish correlation from causation.
- **RQR-005** — Record competing theories, not only the theory preferred by the engineer.
- **RQR-006** — Do not use a research paper as proof of a product feature unless a testable mapping has been made.
- **RQR-007** — For every proposed computational mechanism, specify what evidence would disconfirm it.
- **RQR-008** — Refresh the literature review during the project; research may change.

---

# 26. Major open research questions

These questions must be investigated and answered through research and experiments. The document intentionally does not prescribe unsupported answers.

1. **OQ-001** — What is the smallest practical individual cognitive subsystem that still demonstrates persistent independent cognition rather than a static persona?
2. **OQ-002** — What should the Shared Brain contain: model weights, shared knowledge, reusable cognitive procedures, learning algorithms, skill libraries or a combination?
3. **OQ-003** — How can one logical Shared Brain serve many individuals without becoming a bottleneck or leaking private context?
4. **OQ-004** — Which cognition should be local to an individual, and which should be implemented as shared services?
5. **OQ-005** — How should individual learning affect local parameters without causing catastrophic forgetting?
6. **OQ-006** — What kinds of knowledge can be generalized and promoted to the Shared Brain safely?
7. **OQ-007** — How can the platform distinguish knowing, remembering, inferring, believing and experiencing?
8. **OQ-008** — What is the minimum useful body model for grounding perception and action?
9. **OQ-009** — Which interoceptive and homeostatic variables materially improve behaviour in a simulated environment?
10. **OQ-010** — How should affective states be represented and evaluated without claiming subjective emotion?
11. **OQ-011** — Which developmental mechanisms are sufficiently understood to simulate, and which require a simplified model?
12. **OQ-012** — How can relationships and social development be modeled without reducing people to simplistic scores?
13. **OQ-013** — How should culture be represented as dynamic, mixed, contested and learnable?
14. **OQ-014** — How should genetic-like inheritance and cultural transmission interact without confusing them?
15. **OQ-015** — What does a credible self-improvement loop look like, and how can it be prevented from modifying safety constraints?
16. **OQ-016** — What scale of individuals is feasible on a specific CPU and memory budget?
17. **OQ-017** — What is the right separation between a language model, a cognitive architecture, a planner, a memory system and a tool-using agent?
18. **OQ-018** — Which functions should be neural, symbolic, algorithmic, simulated or delegated to tools?
19. **OQ-019** — Can a small individual brain plus shared cognitive substrate outperform a conventional independent-agent baseline on defined tasks and resource usage?
20. **OQ-020** — What evidence would justify describing a capability as human-inspired, human-level on a benchmark, or genuinely human-equivalent? The default is to avoid the final claim.

---

# 27. Initial risk register

| Risk ID | Risk | Impact | Mitigation / evidence required |
|---|---|---|---|
| R-001 | "Brain" remains metaphorical and has no measurable definition | Architecture cannot be evaluated | Define operational components and acceptance tests before implementation |
| R-002 | Shared Brain becomes a central bottleneck | Poor scalability | Benchmark concurrency; cache safely; separate logical governance from physical deployment |
| R-003 | Individual brains are only prompts/personas | No genuine persistent differentiation | Require persistent state, planning, memory and learning tests |
| R-004 | Private memory leaks between entities | Privacy failure | Namespaces, capability access and adversarial isolation tests |
| R-005 | Shared learning contaminates common knowledge | Collective degradation | Provenance, review, validation, staging and rollback |
| R-006 | CPU requirement is incompatible with selected model size | Project infeasible | Early hardware baseline and compact-model experiments |
| R-007 | Too much human biology is attempted too early | Endless research and no product | Fidelity tiers, scope gates and limited MVP body model |
| R-008 | Consciousness or emotion claims exceed evidence | Misrepresentation and ethical risk | Operational definitions and careful language |
| R-009 | Generational creation causes uncontrolled population growth | Compute/resource exhaustion | Quotas, approval, lineage tracking and kill controls |
| R-010 | Culture model stereotypes groups | Social harm and poor simulation | Multiple sources, configurable identities and review |
| R-011 | Agent-generated research contains fabricated citations | Faulty requirements | Verify references against original sources |
| R-012 | Coding agents make unreviewed architectural changes | Unstable foundation | ADRs, requirement traceability, tests and human approval gates |
| R-013 | World simulation is mistaken for real-world control | Misleading product claims | Strict simulated-world boundary and interface disclosure |
| R-014 | Economic simulation is connected to real assets prematurely | Financial and legal exposure | Closed sandbox and separate approval process |
| R-015 | Excessive scope prevents first demonstration | No proof of core architecture | Build vertical slices and enforce release gates |

---

# 28. Engineering workflow for Claude Code and Codex

The founder intends to use Claude Code for research, planning, specification review and terminal-based development assistance, and OpenAI Codex for approved implementation work. These tools are assistants, not autonomous authorities.

## 28.1 Repository structure recommendation

```text
artificial-human-ai/
├── CLAUDE.md
├── AGENTS.md
├── README.md
├── docs/
│   ├── ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md
│   ├── RESEARCH_REGISTER.md
│   ├── REQUIREMENTS_TRACEABILITY.md
│   ├── ARCHITECTURE_OVERVIEW.md
│   ├── SECURITY_AND_SAFETY.md
│   ├── DATA_AND_MEMORY_MODEL.md
│   ├── CPU_BENCHMARK_PLAN.md
│   └── decisions/
│       ├── ADR-0001-two-brain-boundaries.md
│       └── ADR-template.md
├── research/
│   ├── literature-notes/
│   ├── hypotheses/
│   ├── experiments/
│   └── datasets-register.md
├── requirements/
│   ├── functional/
│   ├── non-functional/
│   └── acceptance-tests/
├── architecture/
├── prototypes/
├── src/
├── tests/
├── benchmarks/
└── security/
```

## 28.2 Research workflow

1. **RWF-001** — Read the relevant requirement IDs.
2. **RWF-002** — Search primary and review literature.
3. **RWF-003** — Verify bibliographic details and claims.
4. **RWF-004** — Record findings, limitations, competing views and confidence.
5. **RWF-005** — Translate findings into a testable computational hypothesis.
6. **RWF-006** — Propose at least two design alternatives for major architectural choices.
7. **RWF-007** — Review the proposal independently.
8. **RWF-008** — Create or update an ADR.
9. **RWF-009** — Only then propose implementation tasks.

## 28.3 Implementation workflow

1. **IWF-001** — Select a small, approved requirement set.
2. **IWF-002** — Write acceptance tests before or alongside implementation.
3. **IWF-003** — Identify affected modules and data boundaries.
4. **IWF-004** — Create an isolated branch/worktree.
5. **IWF-005** — Implement the smallest vertical slice.
6. **IWF-006** — Run unit, integration, privacy, performance and regression tests as applicable.
7. **IWF-007** — Record CPU/memory benchmark results.
8. **IWF-008** — Update documentation and traceability.
9. **IWF-009** — Review generated code for correctness, security and maintainability.
10. **IWF-010** — Merge only after acceptance criteria pass.

## 28.4 Prohibited shortcuts

- **PROH-001** — Do not build the entire platform as one agent prompt.
- **PROH-002** — Do not use a collection of Markdown files as the only implementation of cognition.
- **PROH-003** — Do not copy the same large model per entity without benchmarking and justification.
- **PROH-004** — Do not use a vector database as the only memory architecture.
- **PROH-005** — Do not equate role prompts with learned professional competence.
- **PROH-006** — Do not equate simulated emotion with subjective feeling.
- **PROH-007** — Do not make unbounded autonomous tool calls or self-replication.
- **PROH-008** — Do not add unverified research statements to the master requirements as facts.
- **PROH-009** — Do not modify core architecture solely because an agent suggests a fashionable framework.
- **PROH-010** — Do not start building economy, reproduction or world-control features before the core architecture passes earlier gates.

---

# 29. Decisions required from the founder

The following choices should be finalized during Phase 0. The engineering team must not invent values silently.

| Decision | Current position | What must be decided |
|---|---|---|
| CPU reference hardware | CPU-first | Exact CPU, RAM, OS and storage baseline |
| Initial population | Two entities | Confirm first demonstration size and next scale target |
| Individual brain implementation | Open | Compact model, controller, hybrid system or combination |
| Shared Brain implementation | One logical shared brain | Shared model, shared capability services, common knowledge, hybrid design |
| Local model use | CPU-first | Whether external LLMs are allowed for research only, runtime, or neither |
| First language | Open | Initial language(s), with Tamil as a priority cultural/language option if desired |
| First world | Controlled simulation | Scope, geography, action set and world fidelity |
| Body fidelity | Abstract first | Variables and physiology depth in MVP |
| Male/female initial profiles | Requested initial scenario | Define representation without stereotypes; decide future identity support |
| Culture package | Tamil traditions desired | Which specific traditions, region/community, sources and family choices |
| Economy | Simulated only | Initial assets, ledger and allowed activities |
| Generation | Controlled | Authorization, inheritance schema and population limits |
| Time travel | Simulation timeline controls | Checkpoint, replay and alternate-branch semantics |
| Data governance | Private by default | Retention, deletion, export and backup policies |

---

# 30. Definition of the first MVP

The first MVP is deliberately narrow. It is the smallest demonstration that proves the central architecture, not the entire human vision.

### Must have

- **MVPM-001** — one logical Shared Brain;
- **MVPM-002** — two independent individual brains;
- **MVPM-003** — two persistent identities;
- **MVPM-004** — different personal goals and contextual state;
- **MVPM-005** — separate private memory stores;
- **MVPM-006** — shared foundational knowledge/capability access;
- **MVPM-007** — controlled contribution of a validated general knowledge item;
- **MVPM-008** — basic planning and task execution;
- **MVPM-009** — one small learning pathway per individual;
- **MVPM-010** — a basic collaboration task;
- **MVPM-011** — CPU-only execution;
- **MVPM-012** — versioning, logs, tests and reproducible benchmarks.

### Should have, if feasible without destabilizing the MVP

- **MVPS-001** — basic simulated body state (energy/fatigue);
- **MVPS-002** — simple sensory/action loop in a small world;
- **MVPS-003** — elementary affective appraisal model;
- **MVPS-004** — basic professional competency assessment.

### Explicitly out of MVP

- **MVPX-001** — claims of consciousness or sentience;
- **MVPX-002** — full biological organ simulation;
- **MVPX-003** — unrestricted autonomous agents;
- **MVPX-004** — realistic human reproduction;
- **MVPX-005** — unrestricted self-replication;
- **MVPX-006** — complete society or civilization;
- **MVPX-007** — real financial transactions;
- **MVPX-008** — real-world environmental control;
- **MVPX-009** — literal time travel;
- **MVPX-010** — production-ready autonomous economy;
- **MVPX-011** — human-equivalent general intelligence.

---

# 31. Final product principle

The system must never lose the distinction between the individual and the collective.

An individual is not merely a role, a prompt, a file, a copy of a model or an entry in a database. The product must give each entity an independently maintained cognitive state, personal history, goals, learning trajectory and bounded agency.

The Shared Brain is not a replacement for the individual. It is the common cognitive foundation through which the population can reuse capabilities and access validated knowledge.

The body, needs, senses, environment, relationships, culture and developmental history provide the context in which each individual evolves. The generational system passes selected inherited characteristics forward, while each new individual develops its own experiences and identity.

**The product's defining architecture is therefore: one small individual brain per entity, one logical Shared Brain for the population, and a rich simulated human-development environment connecting them.**

---

## Appendix A — Requirement status vocabulary

- **Proposed:** included in this vision but not yet reviewed.
- **Research required:** scientific or technical feasibility must be investigated.
- **Approved:** founder has accepted the requirement and its interpretation.
- **Designed:** architecture and interfaces are documented.
- **Implemented:** code exists.
- **Verified:** acceptance tests and evidence pass.
- **Deferred:** intentionally postponed with a reason and revisit condition.
- **Rejected:** explicitly removed by founder decision.

No agent may label a requirement "verified" merely because code compiles or a demo looks convincing.

## Appendix B — Required artifact templates

### Research note

```text
ID:
Question:
Why it matters:
Sources:
What is established:
What is disputed:
What is unknown:
Engineering hypothesis:
Proposed experiment:
Metrics:
Risks and limitations:
Recommendation:
Reviewer:
```

### Architecture Decision Record

```text
ADR ID:
Title:
Status:
Context:
Requirements affected:
Options considered:
Evidence:
Trade-offs:
Decision:
Consequences:
Test plan:
Revisit trigger:
Approver:
```

### Requirement change request

```text
Change ID:
Requirement IDs affected:
Requested change:
Reason:
Scientific/technical evidence:
Impact on architecture:
Impact on privacy/safety:
Impact on CPU/resources:
Acceptance test changes:
Founder decision:
```

### Experiment record

```text
Experiment ID:
Hypothesis:
Baseline:
Independent variables:
Controlled variables:
Dataset/task set:
Hardware/software versions:
Procedure:
Metrics:
Results:
Failure cases:
Reproducibility data:
Conclusion:
Next experiment:
```

---

## Appendix C — Change record for version 0.2 and index of prose requirements

Version 0.2 was produced under founder decision D8 of 2026-11-30 (`docs/decisions/DECISION_LOG.md`). The unmodified v0.1 is kept at `docs/archive/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS_v0.1.md`.

### C.1 What changed

1. **IDs added to list items.** 401 previously unnumbered list items in 38 lists received an ID, inserted in bold at the start of the item. No item text was changed, added or removed.
2. **IDs assigned to prose requirements.** Normative sentences that are not list items are indexed in C.3. The sentences themselves are unchanged in place.
3. **Citation metadata repaired** in §25.2: the title of the third Harvard Center on the Developing Child page, and the authors, title, journal and DOI of the 2026 consciousness review.
4. **Not changed in v0.2:** every requirement that already had an ID; all section text; the roadmap in §24.

### C.2 ID prefixes added

| Prefix | List | Items |
|---|---|---|
| RULE | Rules for every AI coding and research agent (§0) | 12 |
| SUCC | Success criteria (§1.2) | 10 |
| PERD | Sensory domains (§8.1) | 10 |
| BODYD | Body domains (§8.2) | 10 |
| PHYS | Physiological systems to map (§8.3) | 14 |
| NEEDL | Candidate needs (§8.4) | 12 |
| AFFD | Affect research domains (§8.5) | 10 |
| COGF | Cognitive functions (§8.6) | 20 |
| LANGC | Language capabilities (§8.7) | 9 |
| CREAD | Creativity, play and aesthetics (§8.9) | 7 |
| STAGE | Life stages (§9.1) | 8 |
| MEMC | Memory classes (§10.1) | 12 |
| LARCH | Learning architecture elements (§11.1) | 10 |
| PROF | Example professions (§11.3) | 12 |
| SOCC | Social capabilities (§12.1) | 14 |
| CULTD | Cultural domains (§13.1) | 13 |
| REP | Representation principles (§14.1) | 5 |
| DNAF | Candidate genotype fields (§14.3) | 10 |
| WORK | Work and organization capabilities (§15.1) | 10 |
| WCAP | World capabilities (§16.1) | 12 |
| TCTL | Timeline controls (§16.3) | 8 |
| IMPL | Improvement levels (§17) | 3 |
| CPUP | CPU engineering practices (§18.1) | 10 |
| CPUR | Benchmark report fields (§18.2) | 13 |
| IAM | Identity and access boundaries (§20.1) | 6 |
| AUT | Autonomy limits (§20.2) | 6 |
| TEL | Required telemetry (§21.1) | 16 |
| EVAL | Evaluation principles (§21.2) | 9 |
| QDIM | Core quality dimensions (§21.3) | 12 |
| RTRK | Research tracks (§25.1) | 14 |
| RQR | Research quality rules (§25.3) | 8 |
| OQ | Open research questions (§26) | 20 |
| RWF | Research workflow (§28.2) | 9 |
| IWF | Implementation workflow (§28.3) | 10 |
| PROH | Prohibited shortcuts (§28.4) | 10 |
| MVPM | MVP must have (§30) | 12 |
| MVPS | MVP should have (§30) | 4 |
| MVPX | Explicitly out of MVP (§30) | 11 |

### C.3 Index of prose requirements

Each ID refers to the quoted sentence in the stated section.

| ID | Section | Sentence |
|---|---|---|
| PRS-001 | §1.3 | "The product must describe its capabilities accurately." |
| PRS-002 | §4.1 | "The system must not deceive real users about who controls it." |
| PRS-003 | §4.2 | "They must not be granted unrestricted access to another individual's private memory or privileged administrative controls." |
| PRS-004 | §4.3 | "No implementation agent may be the sole author and approver of its own acceptance evidence." |
| PRS-005 | §4.4 | "The user interface must disclose that the entities are AI simulations, not biological people." |
| PRS-006 | §5.2 | "The engineer must compare at least three feasible approaches before committing to the implementation" |
| PRS-007 | §8 | "Each capability must have a defined simulation fidelity level, operational definition, dependencies and acceptance tests." |
| PRS-008 | §8.8 | "The chosen model must be scientifically justified and must not turn contested personality theories into facts." |
| PRS-009 | §9.1 | "Development rates may be accelerated for simulation experiments but must be recorded." |
| PRS-010 | §9.3 | "The implementation must model interaction quality, consistency and context rather than reducing attachment to a single score." |
| PRS-011 | §10 | "The system must represent these differences." |
| PRS-012 | §10.3 | "The system must represent these separately." |
| PRS-013 | §10.4 | "The shared item must preserve source attribution and must not expose unrelated personal details." |
| PRS-014 | §11.3 | "It must not be a single persona string." |
| PRS-015 | §12.3 | "Preserve minority opinions and evidence trails where relevant; do not force consensus by deleting disagreement." |
| PRS-016 | §13 | "Cultural data must be configurable, sourced and versioned." |
| PRS-017 | §13.2 | "This must be implemented as an optional, configurable cultural package rather than a universal requirement for every Tamil entity." |
| PRS-018 | §13.3 | "The platform must distinguish descriptive simulation of beliefs from platform-level rules governing safety and rights." |
| PRS-019 | §14 | "This is an initial scenario, not a restriction on the future population." |
| PRS-020 | §14.2 | "It must only occur in the simulated environment and under administrator-defined rules." |
| PRS-021 | §14.3 | "The AI DNA must not contain administrator secrets, private parent memories, authentication credentials, unrestricted system instructions or full executable code copied from a parent." |
| PRS-022 | §16 | "Entities receive only the observations available through their body and permitted interfaces; they are not omniscient by default." |
| PRS-023 | §16.4 | "administrative audit data remains truthful and available to authorized operators." |
| PRS-024 | §17 | "These three processes must not be conflated." |
| PRS-025 | §18 | "The engineer must choose an explicit hardware test profile with the founder before setting final numerical performance targets." |
| PRS-026 | §18.2 | "Do not invent targets before selecting a reference machine and workload." |
| PRS-027 | §19 | "These are supporting resources, not a substitute for the brain architecture." |
| PRS-028 | §20 | "Safety must be designed into the platform, not added after autonomy is implemented." |
| PRS-029 | §20.4 | "It must not encode discriminatory treatment as a foundational truth or grant real-world users discriminatory power over people." |
| PRS-030 | §21 | "Every major capability must have observable state and a reproducible test." |
| PRS-031 | §24 | "A complete artificial society must not be attempted as the first milestone." |
| PRS-032 | Appendix A | "No agent may label a requirement "verified" merely because code compiles or a demo looks convincing." |

### C.4 Founder decisions of §29

The fourteen rows of the §29 table are referred to as MD-01 … MD-14 in table order.

### C.4a Version 0.3 — two-brain terminology (founder decision FD-001, 2026-11-30)

The founder confirmed that the architecture has two brains — one independent individual brain per entity and one Shared Brain for the population — and that body, physiology, senses and environment are connected subsystems, not a third brain. Two phrases in v0.1 and v0.2 said otherwise and are corrected: the Phase 0 deliverable in §24 (formerly "three-brain/dual-layer architecture decision") and the ADR file name in §28.1 (now `ADR-0001-two-brain-boundaries.md`). The earlier wording is superseded. No other text changed.

### C.5 Reference verification status

All references in §25.2 were checked on 2026-11-30 and exist with matching details, The ACT-R project site (https://act-r.psy.cmu.edu/) could not be reached directly from the review environment and was verified from the Internet Archive snapshot of 2026-10-06. Details are in `docs/RESEARCH_REGISTER.md` §1.

---

**End of master requirements specification.**
