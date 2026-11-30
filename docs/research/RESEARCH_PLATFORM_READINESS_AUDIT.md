# Research Platform Readiness Audit

**Document ID:** AHAP-AUDIT-002 · **Date:** 2026-11-30
**Scope:** the founder's final Phase 0 task — readiness of the repository, the 100-employee research organization, the collaboration framework, governance, tooling and validation.
**Architecture:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**What this audit is:** a record of what exists and what was checked. Counts, the tree and the validation output were produced by commands when it was written. **It records no scientific finding. No research was authorized or conducted for it, no model was developed, and no benchmark was run.**

---

## 1. Readiness status

**The organization is prepared and research has not started.** All repository and readiness checks pass. Three things outside the repository remain before research evidence can be relied on at a gate: an independent human reviewer, human specialist reviewers where a domain requires them, and the founder's authorization of a first assignment.

## 2. Repository structure

```text
(repository root)
    .gitignore
    AGENTS.md
    CLAUDE.md
    README.md
.claude/
    settings.json
.claude/agents/01-governance-and-integrity/    (10 employee definitions; listed in section 3)
.claude/agents/02-brain-and-mind-sciences/    (14 employee definitions; listed in section 3)
.claude/agents/03-life-and-body-sciences/    (9 employee definitions; listed in section 3)
.claude/agents/04-human-development-and-education/    (8 employee definitions; listed in section 3)
.claude/agents/05-language-and-communication/    (7 employee definitions; listed in section 3)
.claude/agents/06-formal-and-natural-sciences/    (8 employee definitions; listed in section 3)
.claude/agents/07-history-culture-and-belief/    (14 employee definitions; listed in section 3)
.claude/agents/08-arts-and-expression/    (7 employee definitions; listed in section 3)
.claude/agents/09-society-and-institutions/    (10 employee definitions; listed in section 3)
.claude/agents/10-computing-engineering-and-safety/    (13 employee definitions; listed in section 3)
.claude/rules/
    engineering.md
    research-integrity.md
    security.md
    traceability.md
.claude/skills/domain-synthesis/
    SKILL.md
.claude/skills/research-note/
    SKILL.md
.claude/skills/traceability-check/
    SKILL.md
.claude/skills/verify-source/
    SKILL.md
benchmarks/
    cpu_baseline.py
benchmarks/results/
    Qwen3-1.7B-Q8_0.gguf.json
    Qwen3-4B-Q4_K_M.gguf.json
    gemma-4-E2B-it-Q4_0.gguf.json
    granite-4.0-micro-Q4_K_M.gguf.json
    models_manifest.json
docs/
    ARCHITECTURE_OVERVIEW.md
    ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md
    CPU_BENCHMARK_PLAN.md
    DATA_AND_MEMORY_MODEL.md
    REQUIREMENTS_TRACEABILITY.md
    RESEARCH_REGISTER.md
    RISKS_AND_DEPENDENCIES.md
    ROADMAP.md
    SECURITY_AND_SAFETY.md
docs/archive/
    ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS_v0.1.md
    REQUIREMENTS_TRACEABILITY_v0.1.md
docs/decisions/
    ADR-0001-two-brain-boundaries.md
    ADR-0005-learning-and-development.md
    ADR-0006-timelines-and-shared-brain.md
    ADR-0007-forgetting-deletion-audit.md
    ADR-template.md
    DECISION_LOG.md
docs/planning/
    NEXT_EXECUTION_PROMPT.md
    RESEARCH_STARTUP_GUIDE.md
docs/research/
    REPOSITORY_AND_AGENT_ORGANIZATION_AUDIT.md
    RESEARCH_PLATFORM_READINESS_AUDIT.md
docs/reviews/
    INDEPENDENT_REVIEWER_CHARTER.md
    PHASE0_ARCHITECT_REVIEW.md
docs/specifications/
    GENERATIONAL_MODEL_INHERITANCE_SPECIFICATION.md
    PHASE1_INTERFACE_SPECIFICATION.md
    TERM_REGISTRY.md
requirements/acceptance-tests/
    ACCEPTANCE_TESTS.md
research/
    datasets-register.md
research/assignments/
    README.md
research/assignments/RA-0000-infrastructure-test/
    ASSIGNMENT.md
    COLLABORATION_RECORD.md
research/assignments/RA-0000-infrastructure-test/collaboration/
    COL-0000-0001.md
research/domains/
    README.md
research/experiments/
    README.md
research/hypotheses/
    README.md
research/literature-notes/
    README.md
research/organization/
    AGENT_REGISTRY.md
    COLLABORATION_MATRIX.md
    COLLABORATION_RECORD_TEMPLATE.md
    COLLABORATION_REQUEST_TEMPLATE.md
    COLLABORATION_RESPONSE_TEMPLATE.md
    EMPLOYEE_COLLABORATION_PROTOCOL.md
    EMPLOYEE_CONSULTATION_PROTOCOL.md
    FOUNDER_APPROVAL_WORKFLOW.md
    INDEPENDENT_REVIEW_WORKFLOW.md
    ORGANIZATION_CHART.md
    RESEARCH_ASSIGNMENT_TEMPLATE.md
    RESEARCH_CANDIDATE_BACKLOG.md
    RESEARCH_DEPENDENCY_MATRIX.md
    RESEARCH_DISAGREEMENT_PROTOCOL.md
    RESEARCH_GOVERNANCE.md
    RESEARCH_METHODOLOGY.md
    RESEARCH_ORGANIZATION_READINESS.md
    RESEARCH_QUEUE.md
    RESEARCH_REVIEW_PROTOCOL.md
    RESEARCH_SYNTHESIS_WORKFLOW.md
    RESEARCH_WORKFLOW.md
    collaboration_matrix.json
    research_dependencies.json
research/programs/generational-model-inheritance/
    ACCEPTANCE_CRITERIA_TEMPLATE.md
    EXPERIMENT_MATRIX_TEMPLATE.md
    OPEN_QUESTIONS.md
    README.md
    RESEARCH_CHARTER.md
    RESEARCH_QUESTIONS.md
research/templates/
    COLLABORATIVE_RESEARCH_TEMPLATE.md
    DOMAIN_REVIEW_TEMPLATE.md
    EVIDENCE_RECORD_TEMPLATE.md
    EXPERIMENT_PROTOCOL_TEMPLATE.md
    HYPOTHESIS_TEMPLATE.md
    INDEPENDENT_REVIEW_TEMPLATE.md
    INTERDISCIPLINARY_REVIEW_TEMPLATE.md
    PAPER_REVIEW_TEMPLATE.md
    README.md
    RESEARCH_BRIEF_TEMPLATE.md
    RESEARCH_GAP_TEMPLATE.md
    RESEARCH_SYNTHESIS_TEMPLATE.md
    SOURCE_RECORD_TEMPLATE.md
tools/
    validate_repo.py
    validate_research_readiness.py
research/domains/<domain>/README.md    (31 domains; listed in section 5)
benchmarks/.work/    (ignored by git: runtime build and downloaded model files)
```

## 3. Organization structure and the 100 employee inventory

Founder → R001 Chief Research Orchestrator → ten divisions. Chart: `research/organization/ORGANIZATION_CHART.md`. Registry: `research/organization/AGENT_REGISTRY.md`. The roster of roles and divisions was drafted by the architect, because none was supplied, and is open to founder amendment.

| Division | Employees | IDs |
|---|---|---|
| D01 Research Governance and Integrity | 10 | R001–R010 |
| D02 Brain and Mind Sciences | 14 | R011–R024 |
| D03 Life and Body Sciences | 9 | R025–R033 |
| D04 Human Development and Education | 8 | R034–R041 |
| D05 Language and Communication | 7 | R042–R048 |
| D06 Formal and Natural Sciences | 8 | R049–R056 |
| D07 History, Culture and Belief | 14 | R057–R070 |
| D08 Arts and Expression | 7 | R071–R077 |
| D09 Society and Institutions | 10 | R078–R087 |
| D10 Computing, Engineering and Safety | 13 | R088–R100 |
| **Total** | **100** | R001–R100 |

### 3.1 Initial cohort (8) — research leadership and first working group

| ID | Employee | Definition file |
|---|---|---|
| R001 | Chief Research Orchestrator | `.claude/agents/01-governance-and-integrity/r001-chief-research-orchestrator.md` |
| R002 | Research Librarian | `.claude/agents/01-governance-and-integrity/r002-research-librarian.md` |
| R003 | Source Verifier | `.claude/agents/01-governance-and-integrity/r003-source-verifier.md` |
| R004 | Methodology Auditor | `.claude/agents/01-governance-and-integrity/r004-methodology-auditor.md` |
| R011 | Cognitive Science Researcher | `.claude/agents/02-brain-and-mind-sciences/r011-cognitive-science-researcher.md` |
| R034 | Human Development Researcher | `.claude/agents/04-human-development-and-education/r034-human-development-researcher.md` |
| R060 | Tamil Language and Culture Researcher | `.claude/agents/07-history-culture-and-belief/r060-tamil-language-and-culture-researcher.md` |
| R088 | Computer Science Researcher — Local Inference and Learning Systems | `.claude/agents/10-computing-engineering-and-safety/r088-computer-science-researcher-local-inference-and-learning-systems.md` |

### 3.2 The other 92 — DEFINED — NOT IN INITIAL COHORT

Fully defined and available for consultation and assignment; not active.

| ID | Employee | Definition file |
|---|---|---|
| R005 | Requirements Traceability Analyst | `.claude/agents/01-governance-and-integrity/r005-requirements-traceability-analyst.md` |
| R006 | Research Claims and Ethics Reviewer | `.claude/agents/01-governance-and-integrity/r006-research-claims-and-ethics-reviewer.md` |
| R007 | Research Statistician | `.claude/agents/01-governance-and-integrity/r007-research-statistician.md` |
| R008 | Reproducibility Auditor | `.claude/agents/01-governance-and-integrity/r008-reproducibility-auditor.md` |
| R009 | Evidence Synthesis Editor | `.claude/agents/01-governance-and-integrity/r009-evidence-synthesis-editor.md` |
| R010 | Research Programme Planner | `.claude/agents/01-governance-and-integrity/r010-research-programme-planner.md` |
| R012 | Neuroscience Researcher | `.claude/agents/02-brain-and-mind-sciences/r012-neuroscience-researcher.md` |
| R013 | Psychology Researcher | `.claude/agents/02-brain-and-mind-sciences/r013-psychology-researcher.md` |
| R014 | Memory Systems Researcher | `.claude/agents/02-brain-and-mind-sciences/r014-memory-systems-researcher.md` |
| R015 | Attention and Executive Function Researcher | `.claude/agents/02-brain-and-mind-sciences/r015-attention-and-executive-function-researcher.md` |
| R016 | Perception and Multisensory Researcher | `.claude/agents/02-brain-and-mind-sciences/r016-perception-and-multisensory-researcher.md` |
| R017 | Emotion and Affect Researcher | `.claude/agents/02-brain-and-mind-sciences/r017-emotion-and-affect-researcher.md` |
| R018 | Motivation and Needs Researcher | `.claude/agents/02-brain-and-mind-sciences/r018-motivation-and-needs-researcher.md` |
| R019 | Personality and Individual Differences Researcher | `.claude/agents/02-brain-and-mind-sciences/r019-personality-and-individual-differences-researcher.md` |
| R020 | Social Cognition Researcher | `.claude/agents/02-brain-and-mind-sciences/r020-social-cognition-researcher.md` |
| R021 | Consciousness Studies Researcher | `.claude/agents/02-brain-and-mind-sciences/r021-consciousness-studies-researcher.md` |
| R022 | Sleep and Consolidation Researcher | `.claude/agents/02-brain-and-mind-sciences/r022-sleep-and-consolidation-researcher.md` |
| R023 | Judgement and Decision-Making Researcher | `.claude/agents/02-brain-and-mind-sciences/r023-judgement-and-decision-making-researcher.md` |
| R024 | Metacognition and Self-Model Researcher | `.claude/agents/02-brain-and-mind-sciences/r024-metacognition-and-self-model-researcher.md` |
| R025 | Biology Researcher | `.claude/agents/03-life-and-body-sciences/r025-biology-researcher.md` |
| R026 | Physiology and Homeostasis Researcher | `.claude/agents/03-life-and-body-sciences/r026-physiology-and-homeostasis-researcher.md` |
| R027 | Interoception and Embodiment Researcher | `.claude/agents/03-life-and-body-sciences/r027-interoception-and-embodiment-researcher.md` |
| R028 | Genetics and Inheritance Researcher | `.claude/agents/03-life-and-body-sciences/r028-genetics-and-inheritance-researcher.md` |
| R029 | Stress and Endocrine Researcher | `.claude/agents/03-life-and-body-sciences/r029-stress-and-endocrine-researcher.md` |
| R030 | Health, Illness and Disability Researcher | `.claude/agents/03-life-and-body-sciences/r030-health-illness-and-disability-researcher.md` |
| R031 | Aging Researcher | `.claude/agents/03-life-and-body-sciences/r031-aging-researcher.md` |
| R032 | Nutrition and Energy Metabolism Researcher | `.claude/agents/03-life-and-body-sciences/r032-nutrition-and-energy-metabolism-researcher.md` |
| R033 | Sensory Physiology Researcher | `.claude/agents/03-life-and-body-sciences/r033-sensory-physiology-researcher.md` |
| R035 | Infancy and Early Childhood Researcher | `.claude/agents/04-human-development-and-education/r035-infancy-and-early-childhood-researcher.md` |
| R036 | Adolescence Researcher | `.claude/agents/04-human-development-and-education/r036-adolescence-researcher.md` |
| R037 | Adult Learning and Lifespan Researcher | `.claude/agents/04-human-development-and-education/r037-adult-learning-and-lifespan-researcher.md` |
| R038 | Attachment and Caregiving Researcher | `.claude/agents/04-human-development-and-education/r038-attachment-and-caregiving-researcher.md` |
| R039 | Education and Curriculum Researcher | `.claude/agents/04-human-development-and-education/r039-education-and-curriculum-researcher.md` |
| R040 | Assessment and Psychometrics Researcher | `.claude/agents/04-human-development-and-education/r040-assessment-and-psychometrics-researcher.md` |
| R041 | Literacy Researcher | `.claude/agents/04-human-development-and-education/r041-literacy-researcher.md` |
| R042 | Linguistics Researcher | `.claude/agents/05-language-and-communication/r042-linguistics-researcher.md` |
| R043 | Language Acquisition Researcher | `.claude/agents/05-language-and-communication/r043-language-acquisition-researcher.md` |
| R044 | Tamil Linguistics Researcher | `.claude/agents/05-language-and-communication/r044-tamil-linguistics-researcher.md` |
| R045 | Multilingualism and Translation Researcher | `.claude/agents/05-language-and-communication/r045-multilingualism-and-translation-researcher.md` |
| R046 | Pragmatics and Conversation Researcher | `.claude/agents/05-language-and-communication/r046-pragmatics-and-conversation-researcher.md` |
| R047 | Speech and Prosody Researcher | `.claude/agents/05-language-and-communication/r047-speech-and-prosody-researcher.md` |
| R048 | Writing Systems and Reading Researcher | `.claude/agents/05-language-and-communication/r048-writing-systems-and-reading-researcher.md` |
| R049 | Mathematics Researcher | `.claude/agents/06-formal-and-natural-sciences/r049-mathematics-researcher.md` |
| R050 | Physics Researcher | `.claude/agents/06-formal-and-natural-sciences/r050-physics-researcher.md` |
| R051 | Chemistry Researcher | `.claude/agents/06-formal-and-natural-sciences/r051-chemistry-researcher.md` |
| R052 | Geography Researcher | `.claude/agents/06-formal-and-natural-sciences/r052-geography-researcher.md` |
| R053 | Earth Sciences Researcher | `.claude/agents/06-formal-and-natural-sciences/r053-earth-sciences-researcher.md` |
| R054 | Climate and Weather Modelling Researcher | `.claude/agents/06-formal-and-natural-sciences/r054-climate-and-weather-modelling-researcher.md` |
| R055 | Ecology and Environment Researcher | `.claude/agents/06-formal-and-natural-sciences/r055-ecology-and-environment-researcher.md` |
| R056 | Simulation Science Researcher | `.claude/agents/06-formal-and-natural-sciences/r056-simulation-science-researcher.md` |
| R057 | History Researcher | `.claude/agents/07-history-culture-and-belief/r057-history-researcher.md` |
| R058 | Archaeology Researcher | `.claude/agents/07-history-culture-and-belief/r058-archaeology-researcher.md` |
| R059 | Anthropology Researcher | `.claude/agents/07-history-culture-and-belief/r059-anthropology-researcher.md` |
| R061 | Tamil History and Regional Traditions Researcher | `.claude/agents/07-history-culture-and-belief/r061-tamil-history-and-regional-traditions-researcher.md` |
| R062 | South Asian Cultures Researcher | `.claude/agents/07-history-culture-and-belief/r062-south-asian-cultures-researcher.md` |
| R063 | World Cultures Researcher | `.claude/agents/07-history-culture-and-belief/r063-world-cultures-researcher.md` |
| R064 | Kinship and Family Systems Researcher | `.claude/agents/07-history-culture-and-belief/r064-kinship-and-family-systems-researcher.md` |
| R065 | Philosophy Researcher | `.claude/agents/07-history-culture-and-belief/r065-philosophy-researcher.md` |
| R066 | Ethics and Moral Philosophy Researcher | `.claude/agents/07-history-culture-and-belief/r066-ethics-and-moral-philosophy-researcher.md` |
| R067 | Religion Researcher | `.claude/agents/07-history-culture-and-belief/r067-religion-researcher.md` |
| R068 | Mythology and Folklore Researcher | `.claude/agents/07-history-culture-and-belief/r068-mythology-and-folklore-researcher.md` |
| R069 | Ritual and Life-Event Practices Researcher | `.claude/agents/07-history-culture-and-belief/r069-ritual-and-life-event-practices-researcher.md` |
| R070 | Cultural Evolution Researcher | `.claude/agents/07-history-culture-and-belief/r070-cultural-evolution-researcher.md` |
| R071 | Literature Researcher | `.claude/agents/08-arts-and-expression/r071-literature-researcher.md` |
| R072 | Tamil Literature Researcher | `.claude/agents/08-arts-and-expression/r072-tamil-literature-researcher.md` |
| R073 | Storytelling and Narrative Researcher | `.claude/agents/08-arts-and-expression/r073-storytelling-and-narrative-researcher.md` |
| R074 | Visual Arts and Aesthetics Researcher | `.claude/agents/08-arts-and-expression/r074-visual-arts-and-aesthetics-researcher.md` |
| R075 | Music Researcher | `.claude/agents/08-arts-and-expression/r075-music-researcher.md` |
| R076 | Performing Arts Researcher | `.claude/agents/08-arts-and-expression/r076-performing-arts-researcher.md` |
| R077 | Creativity and Play Researcher | `.claude/agents/08-arts-and-expression/r077-creativity-and-play-researcher.md` |
| R078 | Sociology Researcher | `.claude/agents/09-society-and-institutions/r078-sociology-researcher.md` |
| R079 | Economics Researcher | `.claude/agents/09-society-and-institutions/r079-economics-researcher.md` |
| R080 | Simulated Economy Researcher | `.claude/agents/09-society-and-institutions/r080-simulated-economy-researcher.md` |
| R081 | Politics and Governance Researcher | `.claude/agents/09-society-and-institutions/r081-politics-and-governance-researcher.md` |
| R082 | Law Researcher | `.claude/agents/09-society-and-institutions/r082-law-researcher.md` |
| R083 | Institutions and Organizations Researcher | `.claude/agents/09-society-and-institutions/r083-institutions-and-organizations-researcher.md` |
| R084 | Work and Professions Researcher | `.claude/agents/09-society-and-institutions/r084-work-and-professions-researcher.md` |
| R085 | Demography and Population Researcher | `.claude/agents/09-society-and-institutions/r085-demography-and-population-researcher.md` |
| R086 | Social Stratification Researcher | `.claude/agents/09-society-and-institutions/r086-social-stratification-researcher.md` |
| R087 | Conflict and Cooperation Researcher | `.claude/agents/09-society-and-institutions/r087-conflict-and-cooperation-researcher.md` |
| R089 | Cognitive Architectures Researcher | `.claude/agents/10-computing-engineering-and-safety/r089-cognitive-architectures-researcher.md` |
| R090 | Agent Memory Systems Researcher | `.claude/agents/10-computing-engineering-and-safety/r090-agent-memory-systems-researcher.md` |
| R091 | Multi-Agent Systems Researcher | `.claude/agents/10-computing-engineering-and-safety/r091-multi-agent-systems-researcher.md` |
| R092 | Evaluation and Benchmarking Researcher | `.claude/agents/10-computing-engineering-and-safety/r092-evaluation-and-benchmarking-researcher.md` |
| R093 | Continual Learning and Adaptation Researcher | `.claude/agents/10-computing-engineering-and-safety/r093-continual-learning-and-adaptation-researcher.md` |
| R094 | Knowledge Representation Researcher | `.claude/agents/10-computing-engineering-and-safety/r094-knowledge-representation-researcher.md` |
| R095 | World Simulation Engineering Researcher | `.claude/agents/10-computing-engineering-and-safety/r095-world-simulation-engineering-researcher.md` |
| R096 | Software Architecture Researcher | `.claude/agents/10-computing-engineering-and-safety/r096-software-architecture-researcher.md` |
| R097 | Security and Privacy Researcher | `.claude/agents/10-computing-engineering-and-safety/r097-security-and-privacy-researcher.md` |
| R098 | AI Safety and Controlled Autonomy Researcher | `.claude/agents/10-computing-engineering-and-safety/r098-ai-safety-and-controlled-autonomy-researcher.md` |
| R099 | Data Governance and Licensing Researcher | `.claude/agents/10-computing-engineering-and-safety/r099-data-governance-and-licensing-researcher.md` |
| R100 | Systems and Performance Engineering Researcher | `.claude/agents/10-computing-engineering-and-safety/r100-systems-and-performance-engineering-researcher.md` |

Every definition contains: mission, responsibilities, research questions, methodology, evidence and citation requirements, deliverables, tool permissions, reporting and collaboration, consultation and collaboration protocol, evaluation criteria, escalation conditions and boundaries.

## 4. Collaboration architecture

- **One organization.** Each definition states that the employee belongs to one organization, must stay inside its expertise, how to request and answer a consultation, its usual collaborators, its review eligibility, and its escalation path.
- **Mediated communication.** An employee writes a consultation request into the assignment folder; the orchestrator routes it; the response is written beside it. The repository is the shared, auditable medium.
- **Not indiscriminate.** Assignments name the specialists they need; others join when a dependency appears; a sprint has at most eight active employees.
- **Separation of roles.** Author, collaborator, source verifier, methodology auditor, independent reviewer and founder are distinct for any piece of work.
- **Transparency.** A collaboration record per assignment shows who was assigned and consulted, why, what was exchanged, which findings were accepted or rejected, which disagreements remain and who verified. Private reasoning is not recorded.

| Document | Purpose |
|---|---|
| `research/organization/EMPLOYEE_COLLABORATION_PROTOCOL.md` | Principles, forms of collaboration, role separation, escalation, transparency, tool limits |
| `research/organization/EMPLOYEE_CONSULTATION_PROTOCOL.md` | The employee-to-employee question protocol: seventeen fields, statuses, rules |
| `research/organization/RESEARCH_WORKFLOW.md` | The fourteen-step orchestration process, identifiers, folders |
| `research/organization/RESEARCH_SYNTHESIS_WORKFLOW.md` | Building a synthesis from verified evidence |
| `research/organization/RESEARCH_REVIEW_PROTOCOL.md`, `research/organization/INDEPENDENT_REVIEW_WORKFLOW.md` | Who may review what, and the review steps |
| `research/organization/RESEARCH_DISAGREEMENT_PROTOCOL.md` | Disagreement settled by evidence or documented |
| `research/organization/FOUNDER_APPROVAL_WORKFLOW.md` | What needs the founder and how it is recorded |
| `research/organization/RESEARCH_ASSIGNMENT_TEMPLATE.md`, `research/organization/COLLABORATION_REQUEST_TEMPLATE.md`, `research/organization/COLLABORATION_RESPONSE_TEMPLATE.md`, `research/organization/COLLABORATION_RECORD_TEMPLATE.md` | Record formats |

### 4.1 Collaboration matrix

`research/organization/collaboration_matrix.json` (machine-readable) and `research/organization/COLLABORATION_MATRIX.md` (generated from it): for each of the 100 employees, primary and secondary expertise, consultation capabilities, usual collaborators, independent-review eligibility with its independence condition, restrictions and escalation path. 741 collaborator links in total, between 2 and 10 per employee. Connections are potential collaboration, not endorsement. `research/organization/RESEARCH_DEPENDENCY_MATRIX.md` and `research/organization/research_dependencies.json` give domain-level dependencies.

### 4.2 What Claude Code can and cannot do here

Project subagents do not converse with each other directly, and only R001 holds the delegation tool, so collaboration is routed by the orchestrator in each session. There is no native queue or asynchronous messaging between project subagents. A future orchestration interface is described in the collaboration protocol §8 and is **not built**.

### 4.3 Infrastructure test

`research/assignments/RA-0000-infrastructure-test/ASSIGNMENT.md` and its consultation and collaboration records are synthetic, labelled as such, and exist only so the validator can check the record formats. They are not research.

## 5. The 31 research domains

Each README documents purpose, scope, future research questions, knowledge boundaries, employees, collaboration partners and dependencies, evidence requirements, deliverables, relationship to the product, related requirements and specifications, and human review requirements. Every domain is marked NOT STARTED and none contains research content.

| Domain | Employees | Usually depends on |
|---|---|---|
| `research/domains/neuroscience/` | R012, R014, R016, R021, R022, R027, R033 | cognitive-science, psychology, biology, philosophy |
| `research/domains/cognitive-science/` | R011, R014, R015, R016, R020, R024, R089 | neuroscience, psychology, computer-science, language, philosophy |
| `research/domains/psychology/` | R013, R017, R018, R019, R020, R023, R024, R029, R040, R077 | cognitive-science, neuroscience, human-development, sociology, biology |
| `research/domains/biology/` | R025, R026, R027, R028, R029, R030, R031, R032, R033, R055 | neuroscience, psychology, human-development, chemistry |
| `research/domains/human-development/` | R031, R034, R035, R036, R037, R038, R039, R040 | psychology, biology, language, literacy, anthropology, professional-knowledge |
| `research/domains/language/` | R042, R043, R044, R045, R046, R047, R048 | cognitive-science, human-development, literacy, tamil-culture, computer-science |
| `research/domains/literacy/` | R041, R048 | language, human-development, tamil-culture |
| `research/domains/mathematics/` | R049 | computer-science, physics, cognitive-science, economics |
| `research/domains/physics/` | R050, R056 | mathematics, engineering, earth-sciences |
| `research/domains/chemistry/` | R051 | biology, physics, human-development |
| `research/domains/geography/` | R052, R055 | earth-sciences, tamil-culture, history, engineering, sociology |
| `research/domains/earth-sciences/` | R053, R054 | geography, physics, biology |
| `research/domains/history/` | R057, R061 | archaeology, anthropology, tamil-culture, religion, politics |
| `research/domains/archaeology/` | R058 | history, anthropology, tamil-culture |
| `research/domains/anthropology/` | R059, R064, R069, R070 | sociology, history, religion, tamil-culture, world-cultures, human-development |
| `research/domains/tamil-culture/` | R044, R060, R061, R072 | language, history, anthropology, religion, literature, world-cultures, literacy |
| `research/domains/world-cultures/` | R062, R063 | anthropology, tamil-culture, religion, sociology, history |
| `research/domains/philosophy/` | R021, R065, R066 | cognitive-science, neuroscience, religion, law, computer-science |
| `research/domains/religion/` | R067, R069 | anthropology, philosophy, mythology, history, tamil-culture |
| `research/domains/mythology/` | R068 | religion, literature, storytelling, anthropology, tamil-culture |
| `research/domains/literature/` | R071, R072 | storytelling, language, tamil-culture, history, arts |
| `research/domains/storytelling/` | R073 | literature, psychology, cognitive-science, mythology |
| `research/domains/arts/` | R074, R076, R077 | music, literature, psychology, tamil-culture, world-cultures |
| `research/domains/music/` | R075 | arts, tamil-culture, psychology |
| `research/domains/sociology/` | R064, R078, R083, R085, R086, R087 | anthropology, psychology, economics, politics, computer-science |
| `research/domains/economics/` | R023, R079, R080 | sociology, psychology, politics, mathematics, engineering |
| `research/domains/politics/` | R081, R087 | sociology, law, economics, history |
| `research/domains/law/` | R082, R099 | politics, philosophy, computer-science, professional-knowledge |
| `research/domains/computer-science/` | R056, R088, R089, R090, R091, R092, R093, R094, R095, R097, R098, R099 | cognitive-science, engineering, mathematics, law, philosophy |
| `research/domains/engineering/` | R095, R096, R100 | computer-science, physics, economics, geography |
| `research/domains/professional-knowledge/` | R039, R083, R084 | human-development, sociology, law, computer-science |

## 6. Research governance

`research/organization/RESEARCH_GOVERNANCE.md`: the thirteen-step lifecycle from research question to approved knowledge publication; ten kinds of statement kept apart (scientific evidence, historical fact, cultural account, oral tradition, belief, mythology, fiction, computational hypothesis, experimental observation, founder decision); the ten-stage path from research evidence to founder-approved engineering, with an owner, an artefact and a gate at each stage. Research findings never become requirements or Shared Brain knowledge automatically, and consensus never replaces evidence. Method: `research/organization/RESEARCH_METHODOLOGY.md`. Queue: `research/organization/RESEARCH_QUEUE.md` — no assignment authorized.

## 7. Research templates

Twelve templates in `research/templates/`, indexed in `research/templates/README.md`, each with the sixteen common fields.

## 8. Generational model inheritance programme

`research/programs/generational-model-inheritance/README.md` and five companion files record the founder's long-term vision (Model A + Model B → Model C), the invariants to preserve, relevant collaborators and potential dependencies. Status: **NOT STARTED — RESEARCH PENDING**. No mechanism was researched and none is recommended. A draft framework, also not started, is `docs/specifications/GENERATIONAL_MODEL_INHERITANCE_SPECIFICATION.md`.

## 9. Claude Code configuration

| Item | State |
|---|---|
| Employee definitions | 100, in ten division folders; frontmatter limited to documented fields |
| Discovery | 100 of 100 reported by a Claude Code 2.1.332 session start; no warnings for project files; no description-size warning |
| Tool profiles | 92 with `Read, Grep, Glob, WebSearch, WebFetch, Write, Edit`; 5 with `Read, Grep, Glob, Bash, WebSearch, WebFetch, Write, Edit`; 2 with `Read, Grep, Glob, Write`; 1 with `Read, Grep, Glob, Write, Edit, Agent` |
| Rules | four: research integrity, security, traceability, engineering |
| Skills | four: verify-source, research-note, domain-synthesis, traceability-check |
| Settings | deny rules for environment and key files, `secrets/`, `data/`, held-out evaluation folders, and edits to `docs/archive/`; no allow rules |
| Instruction loading | **not confirmed**: the test session was not logged in |

## 10. Codex compatibility

The tooling decision in force is RO-13: the whole project is done with Claude Code. `AGENTS.md` is kept as a short tool-neutral pointer to the same rules, so that Codex or any other tool reading it would follow them (RO-15); `CLAUDE.md` imports it. The rules are stored once, in `.claude/rules/`, as plain Markdown. Not exercised in Codex. The master document still names Codex as the implementation tool; whether it remains approved is open for the founder.

## 11. Acceptance criteria

| # | Criterion | Status | Evidence |
|---|---|---|---|
{crit}

## 12. Validation output

`python3 tools/validate_repo.py`:

```text
{v1}
```

`python3 tools/validate_research_readiness.py`, with the discovery check fed from a real session start:

```text
{v2}
```

These are organization and consistency checks. They do not show that any research finding is correct or that any acceptance test passes; none has been run.

## 13. Security findings

- No secrets, model binaries, papers or protected data are tracked or trackable.
- Settings restrict and do not grant. Read-deny rules are best-effort against shell commands and are a second line of defence.
- Least privilege: five measuring or validating roles have a shell; only R001 can delegate; no employee inherits all tools; none can commit, push or change safety policy.
- Collaboration needs no wider file access: it uses the assignment folder.
- Residual: routing is manual; nothing here has been reviewed by a security specialist or an independent human.

## 14. Missing capabilities

1. No automatic routing, queue or asynchronous messaging between employees.
2. No enforcement at run time of reviewer independence; it is checked in records by the validator.
3. No tooling for a human reviewer to receive and answer escalated consultations; the founder arranges it.
4. No held-out evaluation store exists yet.
5. No source records exist yet in any domain.

## 15. Remaining blockers

1. Founder authorization of a first assignment — research has not started.
2. Independent human reviewer: not appointed.
3. Human specialist reviewers (cultural, Tamil language, legal, medical): none appointed.
4. Final acceptance thresholds: provisional.
5. Final model and reference hardware: not selected; CPU baseline report not written.
6. Benchmark: supplementary pass was still running. Raw result files present: {', '.join(res)}.
7. Instruction-file loading to be confirmed interactively.
8. Founder review of the roster, and of whether Codex remains an approved tool.
9. Entity-treatment policy wording (FD-005) awaits the founder's reading.
10. Master document tooling wording needs a versioned amendment.
