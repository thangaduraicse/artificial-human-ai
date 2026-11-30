# Research Platform Readiness Audit

**Document ID:** AHAP-AUDIT-002 · **Date:** 2026-11-30
**Scope:** the founder's final Phase 0 task — readiness of the repository, the 100-employee research organization, the collaboration framework, governance, tooling and validation.
**Architecture:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**What this audit is:** a record of what exists and what was checked, corrected on the founder's review to separate what was tested from what is only documented. Counts, the tree and the validation output were produced by commands when it was written. **It records no scientific finding. No research assignment was authorized for it, no model was developed, and no benchmark was run for it.**


> **Update, 2026-11-30 — after this document was written.** The founder approved the employee organization (decision-log entry EO-1): identities and names, roles and specializations, divisions, reporting and delegation structure, the initial cohort of eight, the remaining 92, and permissions and review eligibility. Where the text below says the organization is a draft, proposed or awaiting approval, that is superseded. Everything else stands: no research assignment is authorized, and collaboration is documented but not demonstrated.
---

## 1. Readiness status

**Corrected in the Phase 0 correction pass.** The repository holds a prepared structure and a documented process. It is ready for founder review. It is not evidence that the organization operates.

**EMPLOYEE ORGANIZATION STATUS: DRAFT — AWAITING FOUNDER APPROVAL.**

**Research history.** No research assignment was authorized or carried through into the repository under the Phase 0 readiness task. However, an earlier directive briefly initiated literature reviews by four employees: R028, R088, R089 and R093. Two employees completed their reviews before the work was stopped; two were stopped while in progress. The outputs were not used or incorporated into the repository. Whether copies of those outputs remain is covered in `docs/research/PHASE_0_CORRECTION_AND_READINESS_REPORT.md` section B.

**Acceptance criteria:** PASS 22, PARTIAL 5, BLOCKED 1, NOT STARTED 0, NOT APPLICABLE 0 (of 28). Detail in section 11.

**Capability status**

| Capability | Status |
|---|---|
| 100 employee definitions | Defined; founder approval pending |
| Employee specialization and collaboration responsibilities | Documented |
| Employee discovery | Tested to the extent of the recorded Claude Code checks: a session start reported all 100 definitions |
| Consultation request format | Implemented as documentation and templates |
| Consultation response format | Implemented as documentation and templates |
| Mediated routing through R001 | Documented; real operation not demonstrated |
| Employee-to-employee consultation | Not yet demonstrated end to end |
| Collaborative synthesis | Not yet demonstrated through a real assignment |
| Independent review workflow | Documented; operational execution not demonstrated |
| Automatic consultation queue | Not implemented |
| Automatic routing | Not implemented |
| Autonomous employee collaboration | Not demonstrated |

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

### 3.1 Proposed initial cohort (8) — research leadership and first working group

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

Defined; not active. Availability for assignment depends on founder approval of the organization.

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

- **One organization, as documented.** None of what follows has been demonstrated on a real assignment. Each definition states that the employee belongs to one organization, must stay inside its expertise, how to request and answer a consultation, its usual collaborators, its review eligibility, and its escalation path.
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

Claude Code is the current working toolchain (RO-13). Whether Codex is also an approved tool is an open founder decision; it is neither approved nor rejected, and its run-time compatibility is untested. `AGENTS.md` is kept as a short tool-neutral pointer to the same rules, so that Codex or any other tool reading it would follow them (RO-15); `CLAUDE.md` imports it. The rules are stored once, in `.claude/rules/`, as plain Markdown. Not exercised in Codex. The master document still names Codex as the implementation tool; whether it remains approved is open for the founder.

## 11. Acceptance criteria

Statuses: PASS — tested and satisfied. PARTIAL — some parts demonstrated, the whole criterion not. BLOCKED — verification could not be completed because a dependency or environment was unavailable. NOT STARTED — no validation performed. NOT APPLICABLE — outside the approved scope or toolchain.

**Totals: PASS 22, PARTIAL 5, BLOCKED 1, NOT STARTED 0, NOT APPLICABLE 0.**

| # | Criterion | Status | Evidence | Remaining limitation | Founder action required |
|---|---|---|---|---|---|
| 1 | All 100 employees are individually defined | **PASS** | 100 definition files, R001–R100, each with its own mission and responsibilities (readiness validator) | The roster is the architect's draft | Approve or revise the roster |
| 2 | All 100 employees are discoverable | **PASS** | A Claude Code 2.1.332 session start reported 100 of 100 definitions, all unique | Tested by the start-up report only; no employee was invoked | None |
| 3 | All employee identities and IDs are unique | **PASS** | Names and IDs unique; no two definitions share a mission and responsibilities (validator) | Uniqueness of a draft roster | Approve or revise the roster |
| 4 | Eight employees are designated as the initial cohort | **PASS** | Eight definitions and the matrix carry the cohort designation | A proposed cohort; not founder-approved | Approve or revise the initial cohort |
| 5 | The remaining 92 are defined and available | **PASS** | 92 definitions carry DEFINED — NOT IN INITIAL COHORT | Defined; none has been used | Approve or revise the roster |
| 6 | All 100 belong to one collaborative research organization | **PARTIAL** | Every definition has a consultation and collaboration section, and all 100 are in the matrix | Membership is documented. That the 100 operate as one collaborating organization has not been demonstrated | Confirm or revise the collaboration model |
| 7 | The collaboration system is documented and validated | **PARTIAL** | Protocols and templates exist; one synthetic record validates the record format | No real employee-to-employee consultation, no end-to-end research collaboration, no routing through R001 has been demonstrated; no automatic queue or routing is implemented. A synthetic test is not proof of operation | Confirm or revise the collaboration model; authorize a first assignment to exercise it |
| 8 | Employee consultation protocols exist | **PASS** | Consultation protocol with seventeen fields, statuses and rules | Existence only; unused | None |
| 9 | Collaboration matrix is complete | **PASS** | 100 entries, machine-readable and readable, matching the definitions (validator) | Links, expertise labels and review eligibility are a draft | Approve or revise the roster |
| 10 | Research dependency matrix is complete | **PASS** | All 31 domains listed with dependencies | Dependencies are assumptions drawn up before any research | None |
| 11 | Collaboration workflows are documented | **PASS** | Research, synthesis, independent-review and founder-approval workflows exist | Documented only; none has been run | None |
| 12 | Independent review is properly separated | **PARTIAL** | Role separation is documented; every matrix entry carries the independence condition; the validator checks assignment records | No enforcement at run time; never exercised on real work; no independent human reviewer appointed | Appoint the independent human reviewer |
| 13 | Disagreement management is defined | **PASS** | Disagreement protocol exists | Defined only; unused | None |
| 14 | Founder approval workflow is defined | **PASS** | Founder approval workflow exists | Defined only | None |
| 15 | All 31 research domains are documented | **PASS** | 31 READMEs with the eleven required parts, all marked NOT STARTED (validator) | Scope and questions are drafts; no research content | None |
| 16 | Research templates are complete | **PASS** | Twelve templates with the sixteen common fields (validator) | Unused | None |
| 17 | Research governance is complete | **PASS** | Lifecycle, ten kinds of statement, roles, ten-stage research-to-product path | Documented only | None |
| 18 | Claude Code configuration is validated | **PARTIAL** | Tested: agent discovery (100 of 100), skill discovery (4 of 4), settings JSON validity, no warnings for project files | **Not verified:** whether `CLAUDE.md`, `AGENTS.md` and the rules files are loaded. The test session was not logged in. Needs an authenticated interactive session | Run `/memory` in an interactive session, or ask for it to be checked |
| 19 | Codex instruction compatibility is validated | **BLOCKED** | `AGENTS.md` exists as a pointer to the shared rules and does not conflict with `CLAUDE.md` | Run-time compatibility with Codex is unverified: Codex is not installed here, and whether it is an approved tool is an open founder decision. It has been neither approved nor rejected | Confirm the approved toolchain and decide whether Codex is supported |
| 20 | Security and privacy boundaries are documented | **PASS** | Settings deny rules; least-privilege tool profiles; governance and security rules (validator) | Read-deny rules are best-effort against shell commands; not reviewed by a security specialist | None |
| 21 | Research-to-product governance is complete | **PASS** | Ten stages with owner, artefact and gate | Documented only | None |
| 22 | Generational inheritance programme is prepared but not started | **PASS** | Six programme files and the draft framework marked NOT STARTED — RESEARCH PENDING; no research content filed | The programme documents were written without research; literature reviews started under the earlier directive were not used | None now |
| 23 | Repository validation passes | **PASS** | Both validators pass; output in the validation section | Consistency checks only; they prove nothing about scientific correctness or operation | None |
| 24 | Existing requirements and decisions remain traceable | **PASS** | 708 master IDs and 37 founder-decision requirements with one row each; master byte-identical; every recorded decision present | None found | None |
| 25 | No scientific research was conducted during this task | **PARTIAL** | No assignment was authorized or carried into the repository; no research output is in the repository | An earlier directive briefly initiated literature reviews by R028, R088, R089 and R093; two completed, two were stopped. So research activity did occur that day, although not under the readiness task and with no output incorporated | Decide what should be done with the unused outputs outside the repository |
| 26 | No model development was started | **PASS** | No training, merging, generation or download in the readiness task | None found | None |
| 27 | No benchmark was disrupted | **PASS** | No benchmark was started, stopped or modified during the readiness task; the supplementary pass kept running | Earlier, before the readiness task, the architect replaced its own stuck wait loop by starting the supplementary pass directly | None |
| 28 | No commit or push was performed | **PASS** | The readiness task itself left its changes uncommitted | The founder afterwards instructed a commit (`9b844b8`), and the remote now matches it | None |

## 12. Validation output

`python3 tools/validate_repo.py`:

```text
PASS  every master requirement ID has exactly one traceability row  [708 master IDs]
PASS  every founder-decision requirement has exactly one traceability row, numbered without gaps  [37 FDR IDs]
PASS  no duplicate or unknown rows in the traceability matrix
PASS  all acceptance-test references resolve; no duplicate test IDs  [131 tests defined]
PASS  acceptance-test count is the recorded baseline
PASS  all issue references (C-, U-, G-) resolve  [46 issues defined]
PASS  all ADR references resolve; no blocked ADR has been created  [4 ADR files; not yet due: ADR-0002, ADR-0003, ADR-0004, ADR-0008]
PASS  all documentation paths and relative Markdown links resolve from the repository root  [pending by decision: ADR-0002-shared-brain-model-and-runtime.md, CPU_BASELINE_REPORT.md, models_manifest.json]
PASS  no three-brain terminology outside the archive and labelled historical references
PASS  canonical ADR-0001 file is the two-brain one
PASS  master requirements are byte-identical to the last commit and are version 0.3
PASS  archived v0.1 master is version 0.1 and names the current ADR-0001 file (founder decision RO-14)
PASS  100 unique research-employee definitions with valid frontmatter, names, descriptions, tools and required sections  [100 files; combined descriptions 20507 characters, at most about 6835 tokens]
PASS  agent registry agrees with the definition files
PASS  skills and project rules are well formed  [4 skills, 4 rules]
PASS  project settings are valid JSON with the expected deny rules
PASS  CLAUDE.md is concise, states the two-brain invariant, and the engineering rules are in .claude/rules/
PASS  31 approved research domains, each with an individual README and only permitted subfolders; top-level research structure present  [31 domains]
PASS  no research papers or bulk downloads are trackable
PASS  terminology registry: every term has a definition, an existing test and a disclaimer  [33 terms]
PASS  Phase 1 interface specification: eight contracts present; all requirement and test references resolve
PASS  privacy, security and safety requirements each have an acceptance test; hard invariants H-1 to H-7 present
PASS  provisional thresholds are still marked provisional  [19 markers]
PASS  no orphaned documents
PASS  no secrets in tracked or trackable files
PASS  no model binaries or other large files are tracked
PASS  benchmark harness and raw results are in place  [6 raw result files]

27 of 27 checks passed
```

`python3 tools/validate_research_readiness.py` (default run; the live-discovery check is skipped unless a session record is supplied — discovery was tested separately, as recorded in section 9):

```text
PASS  [Employees] R001–R100 all exist, exactly 100 individual definitions  (100 files)
PASS  [Employees] names and IDs are unique; file name matches agent name
PASS  [Employees] frontmatter is valid and uses only documented fields
PASS  [Employees] every definition has mission, responsibilities, methodology, evidence, deliverables, permissions, reporting, collaboration, evaluation and escalation sections
PASS  [Employees] initial cohort of eight designated; the other 92 marked DEFINED — NOT IN INITIAL COHORT  (8 cohort, 92 defined)
PASS  [Employees] each employee has an individual mission and responsibilities (no two alike)
PASS  [Employees] registry matches the definition files
PASS  [Employees] collaboration matrix covers all 100, matches the files, and all its references resolve  (100 entries)
PASS  [Employees] readable collaboration matrix lists all 100
SKIP  [Employees] Claude Code discovery (set AHAP_DISCOVERY_JSONL to a session's stream-json output to check)
PASS  [Domains] 31 approved domains, each README documents all eleven required parts; owners and collaborators resolve  (31 domains)
PASS  [Domains] every domain employee is listed by at least one domain
PASS  [Collaboration] protocols, workflows, matrices and templates exist  (22 documents)
PASS  [Collaboration] consultation protocol defines all seventeen fields and supports unanswered, follow-up, multiple-response, disputed and escalated cases
PASS  [Collaboration] request and response templates together carry all seventeen fields
PASS  [Collaboration] collaboration record covers assignment, consultation, evidence, accepted and rejected findings, disagreements and independent checks
PASS  [Collaboration] separation of author, collaborator, source verifier, methodology auditor, independent reviewer and founder is explicit
PASS  [Collaboration] native-tool limitation and the future orchestration interface are documented; no private reasoning is recorded
PASS  [Collaboration] every consultation record on file is complete and its employee IDs resolve  (1 records)
PASS  [Collaboration] in every assignment on file, verifier, auditor and reviewer are not authors; synthetic tests are labelled  (1 assignments)
PASS  [Research infrastructure] twelve research templates exist and each carries the sixteen common fields
PASS  [Research infrastructure] governance distinguishes the ten kinds of statement and defines the ten research-to-product stages
PASS  [Research infrastructure] queue, dataset register, assignments folder and cross-domain indexes exist
PASS  [Research infrastructure] no research assignment is marked authorized or in progress
PASS  [Research infrastructure] generational inheritance programme framework exists and is marked NOT STARTED — RESEARCH PENDING
PASS  [Research infrastructure] no research content has been filed in any domain or programme
PASS  [Documentation] repository validator: references, requirement IDs, ADRs, acceptance tests, terminology, orphans  (27 of 27 checks passed)
PASS  [Documentation] top-level areas are indexed in the README
PASS  [Security] settings JSON is valid and protects secrets, private data, held-out evaluation material and the archive
PASS  [Security] agent permissions follow least privilege: shell only for five measuring roles, delegation only for R001, no agent inherits all tools
PASS  [Security] no secrets, model binaries, papers or protected data are tracked or trackable
PASS  [Security] rules cover untrusted content, protected data, licences, provenance, retention and deletion
PASS  [Architecture] two-brain invariant is stated in the design and instruction documents and in every employee definition
PASS  [Architecture] every recorded founder decision is still present in the decision log
PASS  [Architecture] no approved decision is silently reversed: ADRs approved, blocked ADRs absent, thresholds provisional, no premature baseline report
PASS  [Architecture] both instruction files exist and CLAUDE.md imports AGENTS.md

Employees: 9 of 9 passed
Domains: 2 of 2 passed
Collaboration: 8 of 8 passed
Research infrastructure: 6 of 6 passed
Documentation: 2 of 2 passed
Security: 4 of 4 passed
Architecture: 4 of 4 passed

35 of 35 readiness checks passed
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

1. Founder approval of the draft employee organization, and founder authorization of a first assignment — no research assignment has been authorized.
2. Independent human reviewer: not appointed.
3. Human specialist reviewers (cultural, Tamil language, legal, medical): none appointed.
4. Final acceptance thresholds: provisional.
5. Final model and reference hardware: not selected; CPU baseline report not written.
6. Benchmark: supplementary pass was still running. Raw result files present: {', '.join(res)}.
7. Instruction-file loading to be confirmed interactively.
8. Founder review of the roster, and of whether Codex remains an approved tool.
9. Entity-treatment policy wording (FD-005) awaits the founder's reading.
10. Master document tooling wording needs a versioned amendment.
