# Repository and Agent Organization Audit

**Document ID:** AHAP-AUDIT-001 · **Date:** 2026-11-30
**Scope:** Phases 3–6 of the repository reorganization approved by the founder on 2026-11-30 (decision-log entries RO-1 … RO-13).
**Architecture:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Point-in-time record.** This audit describes the repository at the end of the reorganization. Later changes — the collaboration framework, the restored tool-neutral instruction file and the readiness work — are in `docs/research/RESEARCH_PLATFORM_READINESS_AUDIT.md`, which is the current audit.
**Nature of this document:** a record of what was done and checked. Counts, the tree and the validation output below were produced by commands at the time of writing, not typed by hand. No product implementation was started. No scientific conclusion, founder-approved architecture, requirement ID or provisional threshold was changed.

---

## 1. Repository tree

```text
(repository root)
    .gitignore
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
    Qwen3-4B-Q4_K_M.gguf.json
    gemma-4-E2B-it-Q4_0.gguf.json
    granite-4.0-micro-Q4_K_M.gguf.json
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
docs/research/
    REPOSITORY_AND_AGENT_ORGANIZATION_AUDIT.md
docs/reviews/
    INDEPENDENT_REVIEWER_CHARTER.md
    PHASE0_ARCHITECT_REVIEW.md
docs/specifications/
    PHASE1_INTERFACE_SPECIFICATION.md
    TERM_REGISTRY.md
requirements/acceptance-tests/
    ACCEPTANCE_TESTS.md
research/
    datasets-register.md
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
    RESEARCH_CANDIDATE_BACKLOG.md
tools/
    validate_repo.py
research/domains/<domain>/README.md    (31 domains: anthropology, archaeology, arts, biology, chemistry, cognitive-science, computer-science, earth-sciences, economics, engineering, geography, history, human-development, language, law, literacy, literature, mathematics, music, mythology, neuroscience, philosophy, physics, politics, professional-knowledge, psychology, religion, sociology, storytelling, tamil-culture, world-cultures)
benchmarks/.work/    (ignored by git: runtime source and build, downloaded model files)
```

## 2. Migration report

### 2.1 Files moved (git renames)

| From | To |
|---|---|
| docs/ACCEPTANCE_TESTS.md (former path) | `requirements/acceptance-tests/ACCEPTANCE_TESTS.md` |
| docs/PHASE0_ARCHITECT_REVIEW.md (former path) | `docs/reviews/PHASE0_ARCHITECT_REVIEW.md` |
| docs/INDEPENDENT_REVIEWER_CHARTER.md (former path) | `docs/reviews/INDEPENDENT_REVIEWER_CHARTER.md` |
| docs/RESEARCH_CANDIDATE_BACKLOG.md (former path) | `research/organization/RESEARCH_CANDIDATE_BACKLOG.md` |

References by bare file name needed no change. Ten references of the form `decisions/…` inside the two moved files that used them were rewritten to `docs/decisions/…`.

### 2.2 Files unchanged in place

The master requirements (byte-identical, v0.3), the traceability matrix, the architecture overview, the research register, the CPU benchmark plan, the roadmap, ADR-0001, ADR-0005, ADR-0006, ADR-0007, the archived traceability matrix v0.1, and the benchmark harness.

### 2.3 Files changed in place

| File | Change |
|---|---|
| `docs/archive/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS_v0.1.md` | One line carries the current ADR-0001 file name, by founder decision RO-14 (section 2.5) |
| `docs/decisions/DECISION_LOG.md` | Entry for this reorganization appended (RO-1 … RO-13) |
| `docs/SECURITY_AND_SAFETY.md` | Two wrong prose-requirement numbers corrected; one path reference updated |
| `docs/RISKS_AND_DEPENDENCIES.md` | One sentence on author/evaluator separation updated |
| `README.md`, `CLAUDE.md` | Rewritten as approved |
| `.gitignore` | Scoped rules for local research downloads added |
| All current documents except the master and the archive | 208 file references rewritten as full paths from the repository root, so that no reference depends on a bare file name or on the referring file's folder. The validator now rejects bare file names |

### 2.4 Files removed

| File | Reason |
|---|---|
| root Codex instruction file (AGENTS.md) | The founder decided the whole project is done with Claude Code (RO-13). Its rules are kept in `.claude/rules/engineering.md`. |

No other document was removed. Every remaining document is referenced by at least one other file (validation check "no orphaned documents").

### 2.5 Archived v0.1 master

One line of the archived v0.1 master differs from the original: line 1583, the ADR file name in the §28.1 folder tree, carries the current file name `docs/decisions/ADR-0001-two-brain-boundaries.md`. It was restored to its original wording during the reorganization and then set to the current name by the founder's decision RO-14, which supersedes RO-7 for that line. Everything else in the archive is unchanged.

### 2.6 New files

Project configuration (`.claude/`): 100 employee definitions, 4 rules, 4 skills, `.claude/settings.json`.
Research: `research/organization/AGENT_REGISTRY.md`, `research/domains/README.md`, 31 domain READMEs, three cross-domain index files, `research/datasets-register.md`.
Documents: `docs/decisions/ADR-template.md`, `docs/specifications/TERM_REGISTRY.md`, `docs/specifications/PHASE1_INTERFACE_SPECIFICATION.md`, this audit, `docs/planning/NEXT_EXECUTION_PROMPT.md`.
Tooling: `tools/validate_repo.py`.

## 3. Inventory of the 100 AI research employees

Each employee is defined by its own file with YAML frontmatter limited to the fields Claude Code documents (`name`, `description`, `tools`, `model`) and an individual body that opens with a table giving employee ID, division, status, home and reporting line, followed by with mission, responsibilities, research questions, methodology, evidence and citation requirements, deliverables, tool permissions, reporting and collaboration, evaluation criteria and escalation conditions.

**No roster or division list was supplied.** The ten divisions and one hundred roles were drafted by the architect to cover the 31 approved domains and are open to founder amendment.

| Division | Employees | Initial cohort |
|---|---|---|
| D01 Research Governance and Integrity | 10 | R001, R002, R003, R004 |
| D02 Brain and Mind Sciences | 14 | R011 |
| D03 Life and Body Sciences | 9 | — |
| D04 Human Development and Education | 8 | R034 |
| D05 Language and Communication | 7 | — |
| D06 Formal and Natural Sciences | 8 | — |
| D07 History, Culture and Belief | 14 | R060 |
| D08 Arts and Expression | 7 | — |
| D09 Society and Institutions | 10 | — |
| D10 Computing, Engineering and Safety | 13 | R088 |
| **Total** | **100** | **8** |

| ID | Role | Status | Tools | Definition file |
|---|---|---|---|---|
| R001 | Chief Research Orchestrator | Initial cohort | Read, Grep, Glob, Write, Edit, Agent | `.claude/agents/01-governance-and-integrity/r001-chief-research-orchestrator.md` |
| R002 | Research Librarian | Initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/01-governance-and-integrity/r002-research-librarian.md` |
| R003 | Source Verifier | Initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/01-governance-and-integrity/r003-source-verifier.md` |
| R004 | Methodology Auditor | Initial cohort | Read, Grep, Glob, Write | `.claude/agents/01-governance-and-integrity/r004-methodology-auditor.md` |
| R005 | Requirements Traceability Analyst | Defined — not in initial cohort | Read, Grep, Glob, Bash, WebSearch, WebFetch, Write, Edit | `.claude/agents/01-governance-and-integrity/r005-requirements-traceability-analyst.md` |
| R006 | Research Claims and Ethics Reviewer | Defined — not in initial cohort | Read, Grep, Glob, Write | `.claude/agents/01-governance-and-integrity/r006-research-claims-and-ethics-reviewer.md` |
| R007 | Research Statistician | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/01-governance-and-integrity/r007-research-statistician.md` |
| R008 | Reproducibility Auditor | Defined — not in initial cohort | Read, Grep, Glob, Bash, WebSearch, WebFetch, Write, Edit | `.claude/agents/01-governance-and-integrity/r008-reproducibility-auditor.md` |
| R009 | Evidence Synthesis Editor | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/01-governance-and-integrity/r009-evidence-synthesis-editor.md` |
| R010 | Research Programme Planner | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/01-governance-and-integrity/r010-research-programme-planner.md` |
| R011 | Cognitive Science Researcher | Initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r011-cognitive-science-researcher.md` |
| R012 | Neuroscience Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r012-neuroscience-researcher.md` |
| R013 | Psychology Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r013-psychology-researcher.md` |
| R014 | Memory Systems Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r014-memory-systems-researcher.md` |
| R015 | Attention and Executive Function Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r015-attention-and-executive-function-researcher.md` |
| R016 | Perception and Multisensory Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r016-perception-and-multisensory-researcher.md` |
| R017 | Emotion and Affect Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r017-emotion-and-affect-researcher.md` |
| R018 | Motivation and Needs Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r018-motivation-and-needs-researcher.md` |
| R019 | Personality and Individual Differences Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r019-personality-and-individual-differences-researcher.md` |
| R020 | Social Cognition Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r020-social-cognition-researcher.md` |
| R021 | Consciousness Studies Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r021-consciousness-studies-researcher.md` |
| R022 | Sleep and Consolidation Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r022-sleep-and-consolidation-researcher.md` |
| R023 | Judgement and Decision-Making Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r023-judgement-and-decision-making-researcher.md` |
| R024 | Metacognition and Self-Model Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/02-brain-and-mind-sciences/r024-metacognition-and-self-model-researcher.md` |
| R025 | Biology Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/03-life-and-body-sciences/r025-biology-researcher.md` |
| R026 | Physiology and Homeostasis Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/03-life-and-body-sciences/r026-physiology-and-homeostasis-researcher.md` |
| R027 | Interoception and Embodiment Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/03-life-and-body-sciences/r027-interoception-and-embodiment-researcher.md` |
| R028 | Genetics and Inheritance Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/03-life-and-body-sciences/r028-genetics-and-inheritance-researcher.md` |
| R029 | Stress and Endocrine Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/03-life-and-body-sciences/r029-stress-and-endocrine-researcher.md` |
| R030 | Health, Illness and Disability Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/03-life-and-body-sciences/r030-health-illness-and-disability-researcher.md` |
| R031 | Aging Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/03-life-and-body-sciences/r031-aging-researcher.md` |
| R032 | Nutrition and Energy Metabolism Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/03-life-and-body-sciences/r032-nutrition-and-energy-metabolism-researcher.md` |
| R033 | Sensory Physiology Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/03-life-and-body-sciences/r033-sensory-physiology-researcher.md` |
| R034 | Human Development Researcher | Initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/04-human-development-and-education/r034-human-development-researcher.md` |
| R035 | Infancy and Early Childhood Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/04-human-development-and-education/r035-infancy-and-early-childhood-researcher.md` |
| R036 | Adolescence Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/04-human-development-and-education/r036-adolescence-researcher.md` |
| R037 | Adult Learning and Lifespan Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/04-human-development-and-education/r037-adult-learning-and-lifespan-researcher.md` |
| R038 | Attachment and Caregiving Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/04-human-development-and-education/r038-attachment-and-caregiving-researcher.md` |
| R039 | Education and Curriculum Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/04-human-development-and-education/r039-education-and-curriculum-researcher.md` |
| R040 | Assessment and Psychometrics Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/04-human-development-and-education/r040-assessment-and-psychometrics-researcher.md` |
| R041 | Literacy Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/04-human-development-and-education/r041-literacy-researcher.md` |
| R042 | Linguistics Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/05-language-and-communication/r042-linguistics-researcher.md` |
| R043 | Language Acquisition Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/05-language-and-communication/r043-language-acquisition-researcher.md` |
| R044 | Tamil Linguistics Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/05-language-and-communication/r044-tamil-linguistics-researcher.md` |
| R045 | Multilingualism and Translation Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/05-language-and-communication/r045-multilingualism-and-translation-researcher.md` |
| R046 | Pragmatics and Conversation Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/05-language-and-communication/r046-pragmatics-and-conversation-researcher.md` |
| R047 | Speech and Prosody Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/05-language-and-communication/r047-speech-and-prosody-researcher.md` |
| R048 | Writing Systems and Reading Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/05-language-and-communication/r048-writing-systems-and-reading-researcher.md` |
| R049 | Mathematics Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/06-formal-and-natural-sciences/r049-mathematics-researcher.md` |
| R050 | Physics Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/06-formal-and-natural-sciences/r050-physics-researcher.md` |
| R051 | Chemistry Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/06-formal-and-natural-sciences/r051-chemistry-researcher.md` |
| R052 | Geography Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/06-formal-and-natural-sciences/r052-geography-researcher.md` |
| R053 | Earth Sciences Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/06-formal-and-natural-sciences/r053-earth-sciences-researcher.md` |
| R054 | Climate and Weather Modelling Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/06-formal-and-natural-sciences/r054-climate-and-weather-modelling-researcher.md` |
| R055 | Ecology and Environment Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/06-formal-and-natural-sciences/r055-ecology-and-environment-researcher.md` |
| R056 | Simulation Science Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/06-formal-and-natural-sciences/r056-simulation-science-researcher.md` |
| R057 | History Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r057-history-researcher.md` |
| R058 | Archaeology Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r058-archaeology-researcher.md` |
| R059 | Anthropology Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r059-anthropology-researcher.md` |
| R060 | Tamil Language and Culture Researcher | Initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r060-tamil-language-and-culture-researcher.md` |
| R061 | Tamil History and Regional Traditions Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r061-tamil-history-and-regional-traditions-researcher.md` |
| R062 | South Asian Cultures Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r062-south-asian-cultures-researcher.md` |
| R063 | World Cultures Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r063-world-cultures-researcher.md` |
| R064 | Kinship and Family Systems Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r064-kinship-and-family-systems-researcher.md` |
| R065 | Philosophy Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r065-philosophy-researcher.md` |
| R066 | Ethics and Moral Philosophy Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r066-ethics-and-moral-philosophy-researcher.md` |
| R067 | Religion Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r067-religion-researcher.md` |
| R068 | Mythology and Folklore Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r068-mythology-and-folklore-researcher.md` |
| R069 | Ritual and Life-Event Practices Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r069-ritual-and-life-event-practices-researcher.md` |
| R070 | Cultural Evolution Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/07-history-culture-and-belief/r070-cultural-evolution-researcher.md` |
| R071 | Literature Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/08-arts-and-expression/r071-literature-researcher.md` |
| R072 | Tamil Literature Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/08-arts-and-expression/r072-tamil-literature-researcher.md` |
| R073 | Storytelling and Narrative Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/08-arts-and-expression/r073-storytelling-and-narrative-researcher.md` |
| R074 | Visual Arts and Aesthetics Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/08-arts-and-expression/r074-visual-arts-and-aesthetics-researcher.md` |
| R075 | Music Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/08-arts-and-expression/r075-music-researcher.md` |
| R076 | Performing Arts Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/08-arts-and-expression/r076-performing-arts-researcher.md` |
| R077 | Creativity and Play Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/08-arts-and-expression/r077-creativity-and-play-researcher.md` |
| R078 | Sociology Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/09-society-and-institutions/r078-sociology-researcher.md` |
| R079 | Economics Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/09-society-and-institutions/r079-economics-researcher.md` |
| R080 | Simulated Economy Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/09-society-and-institutions/r080-simulated-economy-researcher.md` |
| R081 | Politics and Governance Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/09-society-and-institutions/r081-politics-and-governance-researcher.md` |
| R082 | Law Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/09-society-and-institutions/r082-law-researcher.md` |
| R083 | Institutions and Organizations Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/09-society-and-institutions/r083-institutions-and-organizations-researcher.md` |
| R084 | Work and Professions Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/09-society-and-institutions/r084-work-and-professions-researcher.md` |
| R085 | Demography and Population Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/09-society-and-institutions/r085-demography-and-population-researcher.md` |
| R086 | Social Stratification Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/09-society-and-institutions/r086-social-stratification-researcher.md` |
| R087 | Conflict and Cooperation Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/09-society-and-institutions/r087-conflict-and-cooperation-researcher.md` |
| R088 | Computer Science Researcher — Local Inference and Learning Systems | Initial cohort | Read, Grep, Glob, Bash, WebSearch, WebFetch, Write, Edit | `.claude/agents/10-computing-engineering-and-safety/r088-computer-science-researcher-local-inference-and-learning-systems.md` |
| R089 | Cognitive Architectures Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/10-computing-engineering-and-safety/r089-cognitive-architectures-researcher.md` |
| R090 | Agent Memory Systems Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/10-computing-engineering-and-safety/r090-agent-memory-systems-researcher.md` |
| R091 | Multi-Agent Systems Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/10-computing-engineering-and-safety/r091-multi-agent-systems-researcher.md` |
| R092 | Evaluation and Benchmarking Researcher | Defined — not in initial cohort | Read, Grep, Glob, Bash, WebSearch, WebFetch, Write, Edit | `.claude/agents/10-computing-engineering-and-safety/r092-evaluation-and-benchmarking-researcher.md` |
| R093 | Continual Learning and Adaptation Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/10-computing-engineering-and-safety/r093-continual-learning-and-adaptation-researcher.md` |
| R094 | Knowledge Representation Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/10-computing-engineering-and-safety/r094-knowledge-representation-researcher.md` |
| R095 | World Simulation Engineering Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/10-computing-engineering-and-safety/r095-world-simulation-engineering-researcher.md` |
| R096 | Software Architecture Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/10-computing-engineering-and-safety/r096-software-architecture-researcher.md` |
| R097 | Security and Privacy Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/10-computing-engineering-and-safety/r097-security-and-privacy-researcher.md` |
| R098 | AI Safety and Controlled Autonomy Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/10-computing-engineering-and-safety/r098-ai-safety-and-controlled-autonomy-researcher.md` |
| R099 | Data Governance and Licensing Researcher | Defined — not in initial cohort | Read, Grep, Glob, WebSearch, WebFetch, Write, Edit | `.claude/agents/10-computing-engineering-and-safety/r099-data-governance-and-licensing-researcher.md` |
| R100 | Systems and Performance Engineering Researcher | Defined — not in initial cohort | Read, Grep, Glob, Bash, WebSearch, WebFetch, Write, Edit | `.claude/agents/10-computing-engineering-and-safety/r100-systems-and-performance-engineering-researcher.md` |

Tool profiles: researchers have read, search, web and write access and no shell; two auditors (R004, R006) have no web access and cannot edit; six roles that measure or validate (R005, R008, R088, R092, R100) also have a shell; only R001 can delegate.

## 4. Claude Code discovery results

Method: a one-turn non-interactive session of Claude Code 2.1.332 was started in the repository and its start-up report was read.

| Check | Result |
|---|---|
| Employee definitions discovered | **100 of 100**, all names unique, found recursively in ten division subfolders |
| Project skills discovered | 4 of 4 (`verify-source`, `research-note`, `domain-synthesis`, `traceability-check`) |
| Combined description size | 20507 characters, at most about 6835 tokens — under the 15,000-token warning level; no size warning appeared in the debug log |
| Unrecognized-field notices | **0** for this project's agent files. Employee ID, division and status were moved from frontmatter into each definition's body, and discovery was re-run: still 100 of 100. (279 notices in the log concern agents installed at user level, outside this repository) |
| Instruction files loaded | **Not verified.** The test session was not logged in, so it produced no answer, and its start-up report does not list instruction files. To confirm, run `/memory` in an interactive session: it should list `CLAUDE.md` and the four files in `.claude/rules/` |

Documentation facts relied on (checked against the official pages on 2026-11-30): agent folders are scanned recursively and the subfolder does not affect an agent's name; `name` and `description` are the only required fields; rules in `.claude/rules/` load at start with the same priority as project instructions.

## 5. Research organization

- **Domains:** 31 approved domains, each with an individual README (scope, research questions, evidence requirements, relationship to the product, employees). No content subfolders exist yet; they are created with the first content, and the validator rejects any subfolder outside the six-part schema.
- **Schema:** primary-source records, notes, verified evidence, conflicting findings, hypotheses, synthesis — defined once in `research/domains/README.md`.
- **Primary sources** are bibliographic and provenance records with eleven fields. Papers and bulk downloads are ignored by git.
- **Master §28.1 structure preserved:** `research/literature-notes/`, `research/hypotheses/`, `research/experiments/`, `research/datasets-register.md`.
- **Working rule:** the orchestrator runs sprints of at most eight active specialists. All 100 are defined; they are never launched together.
- **Tamil culture:** R060 documents and verifies human sources and prepares material for human review. It is not a cultural authority. ATS-012 still requires qualified human cultural review.

## 6. Documentation updates

| Document | State |
|---|---|
| `docs/specifications/PHASE1_INTERFACE_SPECIFICATION.md` | New, proposed: eight contracts (clock, event ledger, checkpoint and restore, stop control, quotas, audit, baseline arms A–D, body/need/affect stubs). Interfaces only |
| `docs/specifications/TERM_REGISTRY.md` | New, proposed: 33 terms, each with an operational definition, a test and a disclaimer |
| `docs/decisions/ADR-template.md` | New |
| `research/datasets-register.md` | New: four model files and the benchmark task set |
| `README.md`, `CLAUDE.md` | Rewritten |
| Not created, by decision | ADR-0002, ADR-0003, ADR-0004, ADR-0008, the CPU baseline report |

## 7. Validation output

Output of `python3 tools/validate_repo.py` at the time of writing:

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
PASS  benchmark harness and raw results are in place  [5 raw result files]

27 of 27 checks passed
```

What the validator does not prove: that any test in the acceptance-test document passes (none has been implemented); that the content of any research document is correct; or that Claude Code loads the instruction files.

## 8. Security findings

- No secrets found in tracked or trackable files; no tracked file matches an ignore rule.
- `.claude/settings.json` denies reading of environment files, key files, `secrets/`, `data/`, and held-out evaluation folders, and denies editing of `docs/archive/`. Read-deny rules are best-effort for shell commands, so they are a second line of defence, not a guarantee.
- Research employees without a need for it have no shell. None has permission to commit, push or change safety policy.
- Copyrighted research downloads are excluded by scoped ignore rules.
- Residual: the ten divisions and the roster have not been reviewed by the founder; nothing here has been reviewed by an independent human.

## 9. Benchmark status (not a result)

The benchmark was not moved, overwritten or regenerated. The main pass finished for all four models; its raw results and the model download manifest are in `benchmarks/results/`. The supplementary pass (Tamil tasks, repeated trials, item-level failure logging) is running. One process was stopped during this work: a wait loop written by the architect that could never finish, which was replaced by starting the supplementary pass directly; no benchmark run was interrupted and no result was lost. **No conclusion has been drawn and no model or reference hardware has been selected.**

## 10. Remaining blockers

1. Independent human reviewer: not appointed.
2. Final acceptance thresholds: provisional, pending the benchmark and reviewer feedback.
3. Final model selection: pending measured evidence.
4. Final reference hardware: pending measurements.
5. CPU baseline report and ADR-0002: not written, by decision.
6. Entity-treatment policy wording (FD-005): awaiting the founder's reading.
7. Master document still names Codex as the implementation tool; needs a versioned amendment after RO-13.
8. Instruction-file loading: to be confirmed interactively with `/memory`.
9. The roster of 100 roles and ten divisions: awaiting founder review.

## 11. Recommended next research tasks

The single next task is in `docs/planning/NEXT_EXECUTION_PROMPT.md`. After it: the learning-headroom check (E-06); a fluent-speaker review of the Tamil benchmark items; the first research sprint by the initial cohort on the sources that ADRs rely on but that were verified only at abstract or metadata level.

## 12. Instructions that conflict with later founder decisions

The founder's approval document received after the first three commits repeats the original approval and differs from later, specific decisions on three points. The later decisions were left in force and nothing was reversed; each needs the founder's confirmation.

| Point in the approval | Later decision in force | State of the repository |
|---|---|---|
| CLAUDE.md is to import the Codex instruction file | RO-13: the whole project is done with Claude Code; that file was removed and its rules kept in `.claude/rules/engineering.md` | No such file; no import |
| Restore the archived v0.1 line to its original wording | RO-14: the current ADR-0001 file name is used everywhere, including that line | Archive line carries the current name |
| Do not commit | The founder later asked for commits with a specific author | Three local commits exist; the changes made after them are uncommitted |
