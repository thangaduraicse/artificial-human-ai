# Agent Registry — AI Research Employees R001–R100

**EMPLOYEE ORGANIZATION STATUS: APPROVED BY THE FOUNDER (2026-11-30, decision EO-1)**

The founder approved the employee organization on 2026-11-30 (decision-log entry EO-1). The approval covers: employee identities and names; roles and specializations; divisions; reporting and delegation structure; the initial cohort of eight; the remaining 92 employees; and employee permissions and review eligibility. The organization was drafted by the architect, because no roster had been supplied, and is now approved as drafted. IDs R001–R100 are stable.

Approval of the organization does not authorize research. No employee may begin research until the founder authorizes an assignment.

**Document ID:** AHAP-ORG-001 · **Date:** 2026-11-30
**Authority:** founder approval of 2026-11-30 (repository reorganization, section 4).

This registry is an index. **Each employee's role is defined by its own file under `.claude/agents/`; a row here is never a substitute for that definition.** `tools/validate_repo.py` checks that the registry and the definition files agree.

- **IDs** R001–R100 are stable and are never reused.
- **Initial cohort** (8): the first research sprint. The other 92 are fully defined and available for delegation, with status `DEFINED — NOT IN INITIAL COHORT`.
- **Do not launch all 100 at once.** The orchestrator works in sprints of at most eight active specialists.
- **One organization.** How employees consult, review and disagree: `research/organization/EMPLOYEE_COLLABORATION_PROTOCOL.md`. Who can work with whom: `research/organization/collaboration_matrix.json` and `research/organization/COLLABORATION_MATRIX.md`. Structure: `research/organization/ORGANIZATION_CHART.md`.
- The ten divisions and one hundred roles below were drafted by the architect to cover the 31 approved research domains and were approved by the founder on 2026-11-30 (EO-1). Later changes need a founder decision.

## Divisions

| Division | Name | IDs | Lead | Employees |
|---|---|---|---|---|
| D01 | Research Governance and Integrity | R001–R010 | R001 | 10 |
| D02 | Brain and Mind Sciences | R011–R024 | R011 | 14 |
| D03 | Life and Body Sciences | R025–R033 | R025 | 9 |
| D04 | Human Development and Education | R034–R041 | R034 | 8 |
| D05 | Language and Communication | R042–R048 | R042 | 7 |
| D06 | Formal and Natural Sciences | R049–R056 | R049 | 8 |
| D07 | History, Culture and Belief | R057–R070 | R057 | 14 |
| D08 | Arts and Expression | R071–R077 | R071 | 7 |
| D09 | Society and Institutions | R078–R087 | R078 | 10 |
| D10 | Computing, Engineering and Safety | R088–R100 | R088 | 13 |

## Initial research cohort

| ID | Role |
|---|---|
| R001 | Chief Research Orchestrator |
| R002 | Research Librarian |
| R003 | Source Verifier |
| R004 | Methodology Auditor |
| R011 | Cognitive Science Researcher |
| R034 | Human Development Researcher |
| R060 | Tamil Language and Culture Researcher |
| R088 | Computer Science Researcher — Local Inference and Learning Systems |

## D01 — Research Governance and Integrity

| ID | Role | Home domain(s) | Status | Definition |
|---|---|---|---|---|
| R001 | Chief Research Orchestrator | organization | INITIAL COHORT | `.claude/agents/01-governance-and-integrity/r001-chief-research-orchestrator.md` |
| R002 | Research Librarian | organization | INITIAL COHORT | `.claude/agents/01-governance-and-integrity/r002-research-librarian.md` |
| R003 | Source Verifier | organization | INITIAL COHORT | `.claude/agents/01-governance-and-integrity/r003-source-verifier.md` |
| R004 | Methodology Auditor | organization | INITIAL COHORT | `.claude/agents/01-governance-and-integrity/r004-methodology-auditor.md` |
| R005 | Requirements Traceability Analyst | organization | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/01-governance-and-integrity/r005-requirements-traceability-analyst.md` |
| R006 | Research Claims and Ethics Reviewer | organization | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/01-governance-and-integrity/r006-research-claims-and-ethics-reviewer.md` |
| R007 | Research Statistician | organization | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/01-governance-and-integrity/r007-research-statistician.md` |
| R008 | Reproducibility Auditor | organization | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/01-governance-and-integrity/r008-reproducibility-auditor.md` |
| R009 | Evidence Synthesis Editor | organization | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/01-governance-and-integrity/r009-evidence-synthesis-editor.md` |
| R010 | Research Programme Planner | organization | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/01-governance-and-integrity/r010-research-programme-planner.md` |

## D02 — Brain and Mind Sciences

| ID | Role | Home domain(s) | Status | Definition |
|---|---|---|---|---|
| R011 | Cognitive Science Researcher | cognitive-science | INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r011-cognitive-science-researcher.md` |
| R012 | Neuroscience Researcher | neuroscience | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r012-neuroscience-researcher.md` |
| R013 | Psychology Researcher | psychology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r013-psychology-researcher.md` |
| R014 | Memory Systems Researcher | cognitive-science, neuroscience | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r014-memory-systems-researcher.md` |
| R015 | Attention and Executive Function Researcher | cognitive-science | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r015-attention-and-executive-function-researcher.md` |
| R016 | Perception and Multisensory Researcher | cognitive-science, neuroscience | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r016-perception-and-multisensory-researcher.md` |
| R017 | Emotion and Affect Researcher | psychology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r017-emotion-and-affect-researcher.md` |
| R018 | Motivation and Needs Researcher | psychology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r018-motivation-and-needs-researcher.md` |
| R019 | Personality and Individual Differences Researcher | psychology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r019-personality-and-individual-differences-researcher.md` |
| R020 | Social Cognition Researcher | psychology, cognitive-science | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r020-social-cognition-researcher.md` |
| R021 | Consciousness Studies Researcher | philosophy, neuroscience | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r021-consciousness-studies-researcher.md` |
| R022 | Sleep and Consolidation Researcher | neuroscience | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r022-sleep-and-consolidation-researcher.md` |
| R023 | Judgement and Decision-Making Researcher | psychology, economics | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r023-judgement-and-decision-making-researcher.md` |
| R024 | Metacognition and Self-Model Researcher | cognitive-science, psychology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/02-brain-and-mind-sciences/r024-metacognition-and-self-model-researcher.md` |

## D03 — Life and Body Sciences

| ID | Role | Home domain(s) | Status | Definition |
|---|---|---|---|---|
| R025 | Biology Researcher | biology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/03-life-and-body-sciences/r025-biology-researcher.md` |
| R026 | Physiology and Homeostasis Researcher | biology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/03-life-and-body-sciences/r026-physiology-and-homeostasis-researcher.md` |
| R027 | Interoception and Embodiment Researcher | neuroscience, biology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/03-life-and-body-sciences/r027-interoception-and-embodiment-researcher.md` |
| R028 | Genetics and Inheritance Researcher | biology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/03-life-and-body-sciences/r028-genetics-and-inheritance-researcher.md` |
| R029 | Stress and Endocrine Researcher | biology, psychology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/03-life-and-body-sciences/r029-stress-and-endocrine-researcher.md` |
| R030 | Health, Illness and Disability Researcher | biology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/03-life-and-body-sciences/r030-health-illness-and-disability-researcher.md` |
| R031 | Aging Researcher | biology, human-development | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/03-life-and-body-sciences/r031-aging-researcher.md` |
| R032 | Nutrition and Energy Metabolism Researcher | biology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/03-life-and-body-sciences/r032-nutrition-and-energy-metabolism-researcher.md` |
| R033 | Sensory Physiology Researcher | biology, neuroscience | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/03-life-and-body-sciences/r033-sensory-physiology-researcher.md` |

## D04 — Human Development and Education

| ID | Role | Home domain(s) | Status | Definition |
|---|---|---|---|---|
| R034 | Human Development Researcher | human-development | INITIAL COHORT | `.claude/agents/04-human-development-and-education/r034-human-development-researcher.md` |
| R035 | Infancy and Early Childhood Researcher | human-development | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/04-human-development-and-education/r035-infancy-and-early-childhood-researcher.md` |
| R036 | Adolescence Researcher | human-development | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/04-human-development-and-education/r036-adolescence-researcher.md` |
| R037 | Adult Learning and Lifespan Researcher | human-development | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/04-human-development-and-education/r037-adult-learning-and-lifespan-researcher.md` |
| R038 | Attachment and Caregiving Researcher | human-development | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/04-human-development-and-education/r038-attachment-and-caregiving-researcher.md` |
| R039 | Education and Curriculum Researcher | human-development, professional-knowledge | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/04-human-development-and-education/r039-education-and-curriculum-researcher.md` |
| R040 | Assessment and Psychometrics Researcher | human-development, psychology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/04-human-development-and-education/r040-assessment-and-psychometrics-researcher.md` |
| R041 | Literacy Researcher | literacy | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/04-human-development-and-education/r041-literacy-researcher.md` |

## D05 — Language and Communication

| ID | Role | Home domain(s) | Status | Definition |
|---|---|---|---|---|
| R042 | Linguistics Researcher | language | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/05-language-and-communication/r042-linguistics-researcher.md` |
| R043 | Language Acquisition Researcher | language | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/05-language-and-communication/r043-language-acquisition-researcher.md` |
| R044 | Tamil Linguistics Researcher | language, tamil-culture | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/05-language-and-communication/r044-tamil-linguistics-researcher.md` |
| R045 | Multilingualism and Translation Researcher | language | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/05-language-and-communication/r045-multilingualism-and-translation-researcher.md` |
| R046 | Pragmatics and Conversation Researcher | language | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/05-language-and-communication/r046-pragmatics-and-conversation-researcher.md` |
| R047 | Speech and Prosody Researcher | language | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/05-language-and-communication/r047-speech-and-prosody-researcher.md` |
| R048 | Writing Systems and Reading Researcher | literacy, language | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/05-language-and-communication/r048-writing-systems-and-reading-researcher.md` |

## D06 — Formal and Natural Sciences

| ID | Role | Home domain(s) | Status | Definition |
|---|---|---|---|---|
| R049 | Mathematics Researcher | mathematics | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/06-formal-and-natural-sciences/r049-mathematics-researcher.md` |
| R050 | Physics Researcher | physics | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/06-formal-and-natural-sciences/r050-physics-researcher.md` |
| R051 | Chemistry Researcher | chemistry | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/06-formal-and-natural-sciences/r051-chemistry-researcher.md` |
| R052 | Geography Researcher | geography | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/06-formal-and-natural-sciences/r052-geography-researcher.md` |
| R053 | Earth Sciences Researcher | earth-sciences | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/06-formal-and-natural-sciences/r053-earth-sciences-researcher.md` |
| R054 | Climate and Weather Modelling Researcher | earth-sciences | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/06-formal-and-natural-sciences/r054-climate-and-weather-modelling-researcher.md` |
| R055 | Ecology and Environment Researcher | biology, geography | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/06-formal-and-natural-sciences/r055-ecology-and-environment-researcher.md` |
| R056 | Simulation Science Researcher | computer-science, physics | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/06-formal-and-natural-sciences/r056-simulation-science-researcher.md` |

## D07 — History, Culture and Belief

| ID | Role | Home domain(s) | Status | Definition |
|---|---|---|---|---|
| R057 | History Researcher | history | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r057-history-researcher.md` |
| R058 | Archaeology Researcher | archaeology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r058-archaeology-researcher.md` |
| R059 | Anthropology Researcher | anthropology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r059-anthropology-researcher.md` |
| R060 | Tamil Language and Culture Researcher | tamil-culture | INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r060-tamil-language-and-culture-researcher.md` |
| R061 | Tamil History and Regional Traditions Researcher | tamil-culture, history | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r061-tamil-history-and-regional-traditions-researcher.md` |
| R062 | South Asian Cultures Researcher | world-cultures | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r062-south-asian-cultures-researcher.md` |
| R063 | World Cultures Researcher | world-cultures | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r063-world-cultures-researcher.md` |
| R064 | Kinship and Family Systems Researcher | anthropology, sociology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r064-kinship-and-family-systems-researcher.md` |
| R065 | Philosophy Researcher | philosophy | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r065-philosophy-researcher.md` |
| R066 | Ethics and Moral Philosophy Researcher | philosophy | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r066-ethics-and-moral-philosophy-researcher.md` |
| R067 | Religion Researcher | religion | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r067-religion-researcher.md` |
| R068 | Mythology and Folklore Researcher | mythology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r068-mythology-and-folklore-researcher.md` |
| R069 | Ritual and Life-Event Practices Researcher | anthropology, religion | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r069-ritual-and-life-event-practices-researcher.md` |
| R070 | Cultural Evolution Researcher | anthropology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/07-history-culture-and-belief/r070-cultural-evolution-researcher.md` |

## D08 — Arts and Expression

| ID | Role | Home domain(s) | Status | Definition |
|---|---|---|---|---|
| R071 | Literature Researcher | literature | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/08-arts-and-expression/r071-literature-researcher.md` |
| R072 | Tamil Literature Researcher | literature, tamil-culture | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/08-arts-and-expression/r072-tamil-literature-researcher.md` |
| R073 | Storytelling and Narrative Researcher | storytelling | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/08-arts-and-expression/r073-storytelling-and-narrative-researcher.md` |
| R074 | Visual Arts and Aesthetics Researcher | arts | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/08-arts-and-expression/r074-visual-arts-and-aesthetics-researcher.md` |
| R075 | Music Researcher | music | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/08-arts-and-expression/r075-music-researcher.md` |
| R076 | Performing Arts Researcher | arts | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/08-arts-and-expression/r076-performing-arts-researcher.md` |
| R077 | Creativity and Play Researcher | arts, psychology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/08-arts-and-expression/r077-creativity-and-play-researcher.md` |

## D09 — Society and Institutions

| ID | Role | Home domain(s) | Status | Definition |
|---|---|---|---|---|
| R078 | Sociology Researcher | sociology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/09-society-and-institutions/r078-sociology-researcher.md` |
| R079 | Economics Researcher | economics | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/09-society-and-institutions/r079-economics-researcher.md` |
| R080 | Simulated Economy Researcher | economics | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/09-society-and-institutions/r080-simulated-economy-researcher.md` |
| R081 | Politics and Governance Researcher | politics | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/09-society-and-institutions/r081-politics-and-governance-researcher.md` |
| R082 | Law Researcher | law | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/09-society-and-institutions/r082-law-researcher.md` |
| R083 | Institutions and Organizations Researcher | sociology, professional-knowledge | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/09-society-and-institutions/r083-institutions-and-organizations-researcher.md` |
| R084 | Work and Professions Researcher | professional-knowledge | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/09-society-and-institutions/r084-work-and-professions-researcher.md` |
| R085 | Demography and Population Researcher | sociology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/09-society-and-institutions/r085-demography-and-population-researcher.md` |
| R086 | Social Stratification Researcher | sociology | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/09-society-and-institutions/r086-social-stratification-researcher.md` |
| R087 | Conflict and Cooperation Researcher | sociology, politics | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/09-society-and-institutions/r087-conflict-and-cooperation-researcher.md` |

## D10 — Computing, Engineering and Safety

| ID | Role | Home domain(s) | Status | Definition |
|---|---|---|---|---|
| R088 | Computer Science Researcher — Local Inference and Learning Systems | computer-science | INITIAL COHORT | `.claude/agents/10-computing-engineering-and-safety/r088-computer-science-researcher-local-inference-and-learning-systems.md` |
| R089 | Cognitive Architectures Researcher | computer-science, cognitive-science | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/10-computing-engineering-and-safety/r089-cognitive-architectures-researcher.md` |
| R090 | Agent Memory Systems Researcher | computer-science | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/10-computing-engineering-and-safety/r090-agent-memory-systems-researcher.md` |
| R091 | Multi-Agent Systems Researcher | computer-science | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/10-computing-engineering-and-safety/r091-multi-agent-systems-researcher.md` |
| R092 | Evaluation and Benchmarking Researcher | computer-science | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/10-computing-engineering-and-safety/r092-evaluation-and-benchmarking-researcher.md` |
| R093 | Continual Learning and Adaptation Researcher | computer-science | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/10-computing-engineering-and-safety/r093-continual-learning-and-adaptation-researcher.md` |
| R094 | Knowledge Representation Researcher | computer-science | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/10-computing-engineering-and-safety/r094-knowledge-representation-researcher.md` |
| R095 | World Simulation Engineering Researcher | engineering, computer-science | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/10-computing-engineering-and-safety/r095-world-simulation-engineering-researcher.md` |
| R096 | Software Architecture Researcher | engineering | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/10-computing-engineering-and-safety/r096-software-architecture-researcher.md` |
| R097 | Security and Privacy Researcher | computer-science | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/10-computing-engineering-and-safety/r097-security-and-privacy-researcher.md` |
| R098 | AI Safety and Controlled Autonomy Researcher | computer-science | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/10-computing-engineering-and-safety/r098-ai-safety-and-controlled-autonomy-researcher.md` |
| R099 | Data Governance and Licensing Researcher | law, computer-science | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/10-computing-engineering-and-safety/r099-data-governance-and-licensing-researcher.md` |
| R100 | Systems and Performance Engineering Researcher | engineering | DEFINED — NOT IN INITIAL COHORT | `.claude/agents/10-computing-engineering-and-safety/r100-systems-and-performance-engineering-researcher.md` |
