# Requirements Traceability Matrix (RTM)

**Document ID:** AHAP-RTM-001 · **Version:** 0.1 (Phase 0 draft) · **Date:** 2026-11-30
**Baseline:** `docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md` v0.1 (AHAP-MASTER-REQ-001)
**Status:** Draft for founder review. Nothing in this matrix is Approved, Designed, Implemented or Verified.

Every numbered requirement in the master document has exactly one row here. No requirement has been removed, merged or reworded; the "Requirement" column is an abridged pointer, and the master document remains the authoritative text.

## Legend

| Column | Meaning |
|---|---|
| Subsys | Subsystem from master §5.1: S1 lifecycle/identity · S2 individual brain · S3 Shared Brain runtime/governance · S4 individual memory · S5 shared knowledge/capability repo · S6 learning/assessment · S7 body/sensory/action · S8 needs/affect · S9 social · S10 language · S11 skills/work · S12 world · S13 culture/institutions · S14 economy · S15 genotype/lineage · S16 safety/policy · S17 evaluation/audit/observability · S18 admin/UI |
| Phase | Phase in which the requirement is first verified (proposed in `ROADMAP.md`). "P1*" marks a requirement I propose pulling earlier than the master roadmap implies — a proposal, not a change. |
| Status | Appendix A vocabulary. **P** = Proposed, **RR** = Research required. |
| Feas. | **F1** ordinary engineering · **F2** feasible, needs design decision and benchmark · **F3** real research risk, an experiment may fail · **F4** feasible only at reduced fidelity or after the founder resolves the cited issue |
| Verification | Test IDs in `ACCEPTANCE_TESTS.md` (AT-…) and master scenarios (ATS-…) |
| Issues | C-nn contradiction / U-nn unsupported assumption / G-nn gap, all defined in `PHASE0_ARCHITECT_REVIEW.md` |

Coverage check (run from the repository root; prints nothing when every ID in the master document has a row here):

```bash
P='(INV|IBR|SBR|PER|BODY|PHY|NEED|AFF|COG|LANG|IDN|CREA|DEV|FAM|MEM|LEARN|SKILL|SOC|CULT|GEN|DNA|ECON|WORLD|TIME|IMP|CPU-M|DATA|SAFE|ATS|NFR|R)-[0-9]{3}'
comm -23 \
  <(grep -oE "\b$P\b" docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md | sort -u) \
  <(grep -oE "^\| $P" docs/REQUIREMENTS_TRACEABILITY.md | cut -c3- | sort -u)
```

---

## 1. Invariants (§2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| INV-001 | Individual brain per entity | S2 | P1 | RR | F2 | AT-IB-01, AT-IB-02, AT-ID-02 | C-02, C-03 |
| INV-002 | One logical Shared Brain | S3 | P1 | RR | F2 | AT-SB-01, AT-SB-02 | C-04, C-11 |
| INV-003 | Individuality is preserved | S2, S3 | P1 | RR | F3 | AT-IB-01, AT-SB-05, AT-IDN-05 | C-13 |
| INV-004 | Distinct knowledge categories | S4, S5 | P1 | P | F1 | AT-MEM-01, AT-SB-09 | — |
| INV-005 | Provenance and versioning | S4, S5, S17 | P1 | P | F1 | AT-MEM-01, AT-SB-01 | C-05 |
| INV-006 | CPU-first baseline | all | P1 | RR | F2 | AT-CPU-01 | C-06, C-07, C-12 |
| INV-007 | Controlled autonomy | S16 | P1 | P | F2 | AT-SAFE-02, AT-SAFE-03 | — |
| INV-008 | Simulated world boundary | S12, S18 | P1 | P | F1 | AT-SAFE-08, AT-WORLD-04 | — |
| INV-009 | Research before claims; operational definitions | S17 | P0 | P | F1 | AT-OBS-05 | — |
| INV-010 | No uncontrolled replication | S1, S15, S16 | P1 | P | F1 | AT-ID-04, AT-SAFE-02 | — |

## 2. Individual brain (§6)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| IBR-001 | Persistent individual cognitive state | S2 | P1 | P | F1 | AT-ID-02, AT-IB-08 | — |
| IBR-002 | Independent inference and decisions from recorded state | S2 | P1 | RR | F3 | AT-IB-01, ATS-002 | C-13 |
| IBR-003 | Context integration | S2 | P1 | RR | F2 | AT-IB-08 | G-02 |
| IBR-004 | Attention and prioritization, observable | S2 | P1 | RR | F2 | AT-IB-03 | — |
| IBR-005 | Planning and action selection | S2 | P1 | RR | F3 | AT-IB-04 | U-08 |
| IBR-006 | Fallible self-model | S2 | P1 | RR | F2 | AT-IB-05 | U-09 |
| IBR-007 | Independent memory namespace and policy | S4, S16 | P1 | P | F1 | AT-MEM-02, ATS-003 | — |
| IBR-008 | Small and efficient; measured cost | S2 | P1 | RR | F2 | AT-IB-07 | — |
| IBR-009 | Save, pause, resume, checkpoint, migration, archival | S1, S2 | P1 | P | F2 | AT-ID-02, AT-ID-03, AT-ID-05 | C-11 |
| IBR-010 | No prompt-only brain | S2 | P1 | RR | F3 | AT-IB-02 | C-02 |
| IBR-011 | Brain isolation tests | S2, S4 | P1 | P | F1 | AT-MEM-02, AT-ID-02 | — |
| IBR-012 | Degraded operation without Shared Brain | S2 | P1 | RR | F2 | AT-IB-06 | C-03 |

## 3. Shared Brain (§7)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| SBR-001 | Common foundation | S3, S5 | P1 | RR | F2 | AT-SB-05 | — |
| SBR-002 | Version stamping on every response | S3 | P1 | P | F1 | AT-SB-01 | — |
| SBR-003 | Access gateway; no direct mutation | S3, S16 | P1 | P | F1 | AT-SB-02 | — |
| SBR-004 | Knowledge separation | S5 | P1 | P | F1 | AT-SB-09 | — |
| SBR-005 | Contribution pipeline | S5 | P1 | RR | F2 | AT-SB-03, ATS-004 | G-05 |
| SBR-006 | No automatic memory pooling | S3, S5 | P1 | P | F2 | AT-SB-04 | G-06 |
| SBR-007 | Common learning capability; outcome stays individual | S3, S6 | P2 | RR | F2 | AT-LRN-01 | C-02 |
| SBR-008 | Non-destructive evolution | S3 | P1 | RR | F2 | AT-SB-06 | C-11, C-04 |
| SBR-009 | Contribution credit and lineage | S5 | P2 | P | F1 | AT-SB-03 | C-16 |
| SBR-010 | Concurrency and scale benchmark | S3 | P1 | RR | F2 | AT-SB-07 | C-06 |
| SBR-011 | Shared resource degradation | S3 | P1 | P | F2 | AT-SB-08, AT-IB-06 | C-03 |
| SBR-012 | Shared capability tests | S3 | P1 | RR | F2 | AT-SB-05, ATS-002 | C-13 |

## 4. Perception (§8.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| PER-001 | Perception event metadata | S7 | P4 | P | F1 | AT-PER-02 | — |
| PER-002 | Raw input vs interpretation | S7 | P4 | RR | F2 | AT-PER-02 | C-12 |
| PER-003 | Express uncertainty / request observation | S2, S7 | P4 | RR | F3 | AT-PER-03, AT-COG-02 | U-09 |
| PER-004 | Body- and viewpoint-bound sensing | S7, S12 | P4 | P | F1 | AT-PER-01, ATS-009 | — |
| PER-005 | Act to obtain observations | S2, S7 | P4 | RR | F2 | AT-PER-03 | — |
| PER-006 | Different bodies, different percepts | S7 | P4 | P | F1 | AT-PER-04 | — |
| PER-007 | Sensor/action loop | S2, S7, S12 | P4 | RR | F2 | AT-PER-05, ATS-009 | — |

## 5. Body (§8.2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| BODY-001 | Typed state signals to the brain | S7 | P4 (interface stub P1*) | P | F1 | AT-BODY-01 | G-02 |
| BODY-002 | Actions have preconditions, effects, duration, cost | S7, S12 | P4 | P | F1 | AT-BODY-01 | — |
| BODY-003 | Body state constrains action | S7, S12 | P4 | P | F1 | AT-BODY-02 | — |
| BODY-004 | Different body configurations and abilities | S7 | P4 | P | F1 | AT-PER-04, AT-BODY-02 | — |
| BODY-005 | Body state, identity, gender identity, social role separate | S1, S7 | P1 (schema) | P | F1 | AT-BODY-03 | — |
| BODY-006 | Sex does not determine profession, personality, status | S1, S9, S11 | P1 | RR | F3 | AT-BODY-03 | G-08 |

## 6. Physiology (§8.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| PHY-001 | Defined variables and causal links | S7 | P4 | RR | F2 | AT-PHY-01 | — |
| PHY-002 | Bounded homeostatic ranges, set points, adaptive targets | S7, S8 | P4 | RR | F2 | AT-PHY-01 | U-02 |
| PHY-003 | Deviations create needs / protective actions | S7, S8 | P4 | RR | F2 | AT-PHY-03 | U-02 |
| PHY-004 | Exposed assumptions and fidelity limits | S7 | P4 | P | F1 | AT-PHY-01 | — |
| PHY-005 | Not clinically accurate; no diagnosis | S7, S18 | P4 | P | F1 | AT-PHY-04 | — |
| PHY-006 | Explainable body-state changes | S7, S17 | P4 | P | F1 | AT-PHY-02 | — |
| PHY-007 | Abstract illness/injury/disability/recovery | S7 | P4 | RR | F2 | AT-PHY-02, AT-PHY-04 | — |
| PHY-008 | Sleep/circadian links only via testable rules | S7, S4 | P4 | RR | F3 | AT-MEM-09 | U-04 |

## 7. Needs (§8.4)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| NEED-001 | Needs as measurable variables with update rules | S8 | P4 (energy/fatigue P1* optional) | P | F1 | AT-NEED-01 | — |
| NEED-002 | Needs compete and influence attention/action | S8, S2 | P4 | RR | F2 | AT-NEED-02 | U-02 |
| NEED-003 | Individual need priorities | S8 | P4 | P | F1 | AT-NEED-03 | — |
| NEED-004 | Needs not immutable biological truths | S8 | P4 | P | F1 | AT-NEED-03 | — |
| NEED-005 | Planner accounts for fatigue, resources, conflicts | S2, S8 | P4 | RR | F2 | AT-PHY-03, ATS-010 | — |

## 8. Affect (§8.5)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| AFF-001 | Operational definition and update rule per state | S8 | P4 | RR | F2 | AT-AFF-01 | U-05 |
| AFF-002 | Explainable through appraisals, body, memory, context | S8 | P4 | RR | F2 | AT-AFF-02 | — |
| AFF-003 | Uncertainty about another's emotional state | S8, S9 | P4 | RR | F3 | AT-AFF-04 | U-05, U-08 |
| AFF-004 | Configurable, culturally contextual expression | S8, S13 | P5 | RR | F3 | AT-AFF-01, AT-CULT-03 | U-05 |
| AFF-005 | Self-report stored as report | S4, S8 | P4 | P | F1 | AT-AFF-03 | — |
| AFF-006 | No distress-based manipulation of real users | S16, S18 | P1 (policy), P4 | P | F2 | AT-AFF-05 | G-07 |

## 9. Cognition (§8.6)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| COG-001 | Fast reactive vs deliberative | S2 | P1 | RR | F2 | AT-COG-01 | U-11, C-03 |
| COG-002 | Inspectable, testable plans | S2 | P1 | P | F2 | AT-IB-04 | — |
| COG-003 | Confidence, uncertainty, evidence tracked | S2 | P1 | RR | F3 | AT-COG-02 | U-09 |
| COG-004 | States what it does not know; seeks information | S2 | P1 | RR | F3 | AT-COG-02 | U-09 |
| COG-005 | Evaluated on task performance, not fluency | S17 | P1 | P | F1 | AT-COG-03, AT-OBS-03 | C-14 |
| COG-006 | Compare cognitive architecture approaches | — | P0 | P | F1 | `ARCHITECTURE_OVERVIEW.md` §2–§3 | — |

## 10. Language (§8.7)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| LANG-001 | Proficiency as learned capability with levels | S10, S6 | P2 | RR | F4 | AT-LANG-01 | C-01 |
| LANG-002 | Translation preserves uncertainty and cultural context | S10 | P5 | RR | F3 | AT-LANG-04 | C-17 |
| LANG-003 | No lived-experience claims from loaded text | S10, S4 | P1 | RR | F2 | AT-LANG-03 | C-01 |
| LANG-004 | Speaker identity and conversation provenance | S10, S17 | P1 | P | F1 | AT-LANG-02 | — |

## 11. Personality and identity (§8.8)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| IDN-001 | Unique persistent identity and name | S1 | P1 | P | F1 | AT-ID-01 | — |
| IDN-002 | Personality and narrative scoped to individual | S1, S2 | P1 | RR | F2 | AT-IDN-05, AT-MEM-02 | U-06 |
| IDN-003 | Bounded personality evolution with history | S2 | P2 | RR | F2 | AT-IDN-02 | U-06 |
| IDN-004 | Identity not overwritten by profession/gender/culture/mood | S1, S2 | P2 | RR | F2 | AT-IDN-03 | — |
| IDN-005 | Self-narrative distinguishes fact/belief/inference/fiction | S2, S4 | P1 | RR | F2 | AT-IDN-04 | — |
| IDN-006 | Two distinct profiles without gender stereotypes | S1 | P1 | RR | F2 | AT-ID-01, AT-BODY-03 | G-08 |

## 12. Creativity (§8.9)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| CREA-001 | Attributable, versioned outputs | S11, S17 | P3 | P | F1 | AT-CREA-01 | — |
| CREA-002 | Distinguish creation/imitation/retrieval/transformation | S11 | P5 | RR | F3 | AT-CREA-01 | — |
| CREA-003 | Domain-specific rubrics | S6, S17 | P5 | RR | F2 | AT-CREA-02 | C-14 |
| CREA-004 | Copyright and licensing constraints | S16 | P1 | P | F2 | AT-CREA-03 | — |

## 13. Development (§9.2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| DEV-001 | Age, stage, stage history | S1 | P4 | P | F1 | AT-DEV-01 | — |
| DEV-002 | Capabilities via progression/learning, not role label | S2, S6 | P4 | RR | F4 | AT-DEV-02 | C-01 |
| DEV-003 | Caregiver interaction as developmental input | S9 | P4 | RR | F3 | AT-DEV-03, ATS-011 | U-03 |
| DEV-004 | Developmental variation | S2 | P4 | RR | F2 | AT-DEV-04 | U-10 |
| DEV-005 | Early experience influence without unsupported determinism | S2 | P4 | RR | F2 | AT-DEV-04 | U-03 |
| DEV-006 | Lifelong learning | S6 | P2 | RR | F2 | AT-LRN-01 | — |
| DEV-007 | Interventions logged and testable | S17 | P4 | P | F1 | AT-DEV-03 | — |
| DEV-008 | Life history record | S4 | P2 (schema P1*) | P | F1 | AT-DEV-01 | — |
| DEV-009 | Stage constrains actions only where justified | S2, S7 | P4 | RR | F2 | AT-DEV-02 | U-10 |
| DEV-010 | Archival / death simulation preserves records | S1 | P1 (archival), P6 | P | F1 | AT-DEV-05 | G-07 |

## 14. Family (§9.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| FAM-001 | Explicit relationship types and responsibilities | S9 | P4 | P | F1 | AT-FAM-01 | — |
| FAM-002 | Caregiving events recorded for both parties, private | S4, S9 | P4 | P | F1 | AT-FAM-01 | — |
| FAM-003 | Relationships beyond parents | S9 | P4 | P | F1 | AT-FAM-02 | — |
| FAM-004 | Configurable, culturally variable family structures | S9, S13 | P5 | P | F1 | AT-FAM-02 | — |
| FAM-005 | Family role does not dictate profession/status/personality | S9 | P5 | RR | F2 | AT-FAM-02, AT-BODY-03 | G-08 |

## 15. Memory (§10.2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| MEM-001 | One owner per personal memory | S4 | P1 | P | F1 | AT-MEM-01 | — |
| MEM-002 | Provenance, time, context, confidence, sensitivity, retention | S4 | P1 | P | F1 | AT-MEM-01 | — |
| MEM-003 | Encode, retrieve, consolidate, update, correct, forget, delete | S4 | P1 (core), P2 | RR | F2 | AT-MEM-03, AT-MEM-06 | C-05 |
| MEM-004 | Retrieval returns relevance and confidence | S4 | P1 | P | F1 | AT-MEM-03 | — |
| MEM-005 | Conflicting memories without silent overwrite | S4 | P1 | P | F1 | AT-MEM-05 | — |
| MEM-006 | Distinguish experienced / read / heard / inferred / inherited | S4 | P1 | P | F2 | AT-MEM-04, AT-SAFE-07 | — |
| MEM-007 | Summaries keep source links; no fabricated evidence | S4 | P2 | RR | F3 | AT-MEM-07 | — |
| MEM-008 | Model imperfect recall | S4 | P2 | RR | F2 | AT-MEM-06 | C-05 |
| MEM-009 | Retention and deletion obey policy | S4, S16 | P1 | P | F2 | AT-MEM-06 | C-05 |
| MEM-010 | Export, backup, restore, migration | S4 | P1 | P | F1 | AT-MEM-08, AT-ID-05 | — |
| MEM-011 | Consolidation experimentally evaluated | S4, S17 | P2 | RR | F3 | AT-MEM-09 | U-04 |
| MEM-012 | Separate metrics: accuracy, false recall, source, forgetting | S17 | P1 | P | F2 | AT-MEM-03 | — |
| MEM-013 | Dream content labelled synthetic | S4 | P4 (optional) | P | F1 | AT-MEM-01 (class constraint) | — |

## 16. Learning (§11.2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| LEARN-001 | Learning activity record | S6 | P2 | P | F1 | AT-LRN-01 | — |
| LEARN-002 | Knowledge vs skill measured separately | S6 | P2 | P | F2 | AT-LRN-01 | — |
| LEARN-003 | Held-out demonstration before proficiency | S6 | P2 | RR | F3 | AT-LRN-01, AT-LRN-08 | C-01, C-02 |
| LEARN-004 | Transfer tests | S6 | P2 | RR | F3 | AT-LRN-02 | — |
| LEARN-005 | Record uncertainty and conflicting sources | S6, S4 | P2 | P | F2 | AT-LRN-04, AT-MEM-05 | — |
| LEARN-006 | Revision of disproven claims | S6, S4 | P2 | RR | F2 | AT-LRN-04 | — |
| LEARN-007 | Measure forgetting and retention | S6, S17 | P2 | P | F2 | AT-LRN-01, AT-MEM-06 | — |
| LEARN-008 | Request teacher/mentor/resource | S6, S9 | P3 | P | F2 | AT-SOC-02 | — |
| LEARN-009 | Untrusted documents cannot become instructions | S16 | P1 | RR | F2 | AT-LRN-06 | G-04 |
| LEARN-010 | Catastrophic forgetting and regression evaluated | S6, S17 | P2 | RR | F2 | AT-LRN-05 | C-11 |
| LEARN-011 | Controlled experiments for algorithms and curricula | S17 | P2 | P | F1 | AT-OBS-02, AT-OBS-04 | — |
| LEARN-012 | Learning plans; approval for high-impact shared changes | S6, S16 | P2 | P | F1 | AT-SB-03 | — |
| LEARN-013 | Schools, exams, qualifications, certifications | S6, S13 | P5 | P | F1 | AT-LRN-07 | — |
| LEARN-014 | Credential ≠ demonstrated skill | S6, S11 | P2 | P | F1 | AT-LRN-07 | — |

## 17. Skills and professions (§11.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| SKILL-001 | Competency map and prerequisites per profession | S11 | P2 | P | F2 | AT-LRN-03 | — |
| SKILL-002 | Proficiency from practical evidence | S11, S6 | P2 | RR | F3 | AT-LRN-01 | C-07 |
| SKILL-003 | Skills composable into roles | S11 | P3 | P | F2 | AT-SOC-02 | — |
| SKILL-004 | Same profession, different strengths and styles | S11, S2 | P2 | RR | F3 | AT-LRN-03, AT-IDN-05 | C-13 |
| SKILL-005 | Profession change through learning | S11 | P2 | RR | F2 | AT-LRN-03, AT-IDN-03 | — |
| SKILL-006 | Profession does not limit curiosity/general knowledge | S11, S3 | P2 | P | F1 | AT-SB-05 | — |
| SKILL-007 | Tool permissions and responsibility boundaries | S11, S16 | P1 | P | F1 | AT-SAFE-03, AT-SAFE-04 | — |
| SKILL-008 | Declared skill unverified until assessed | S11, S6 | P2 | P | F1 | AT-LRN-07 | C-01 |

## 18. Social (§12.2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| SOC-001 | Contextual, asymmetric, evolving relationship state | S9 | P3 | P | F2 | AT-SOC-01 | — |
| SOC-002 | Observed behaviour vs inferred intention/emotion | S9, S4 | P3 | RR | F2 | AT-AFF-04 | U-08 |
| SOC-003 | Evidence- and context-based trust | S9 | P3 | RR | F2 | AT-SOC-01 | — |
| SOC-004 | Disagree and refuse within boundaries | S9, S2 | P3 | RR | F3 | AT-SOC-03 | C-13 |
| SOC-005 | Social memory private by default | S4, S9 | P3 | RR | F2 | AT-SOC-04 | G-06 |
| SOC-006 | Collaboration: assign, update, hand off, review, resolve | S9, S11 | P3 | RR | F3 | AT-SOC-02, ATS-008 | C-07 |
| SOC-007 | Record each contribution to group work | S9, S17 | P3 | P | F1 | AT-SOC-02 | — |
| SOC-008 | Authority not inferred from sex/gender/caste/religion/ancestry | S9, S16 | P3 | RR | F3 | AT-BODY-03 | G-08 |
| SOC-009 | Multiple family and community structures | S9, S13 | P5 | P | F1 | AT-FAM-02 | — |
| SOC-010 | Relationships not presented as proof of a real bond | S18 | P3 | P | F1 | AT-SOC-06, AT-SAFE-08 | — |

## 19. Culture (§13.2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| CULT-001 | Package source, region, community, period, language, uncertainty | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |
| CULT-002 | Rituals configurable by family/community | S13 | P5 | P | F1 | AT-CULT-02, ATS-012 | — |
| CULT-003 | Religion individually configurable and changeable | S13, S1 | P5 | P | F2 | AT-CULT-03 | — |
| CULT-004 | Respectful representation with provenance | S13 | P5 | RR | F2 | AT-CULT-01, AT-CULT-04 | G-09 |
| CULT-005 | Learning about a culture ≠ membership | S13, S4 | P5 | RR | F2 | AT-LANG-03 | — |
| CULT-006 | Caste modelling without encoded superiority | S13, S16 | P5 | RR | F3 | AT-CULT-03 | G-08 |
| CULT-007 | Multiple and mixed cultural identities | S13 | P5 | P | F2 | AT-CULT-05 | — |

## 20. Generation and genotype (§14.2, §14.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| GEN-001 | Creation requires authorized lifecycle operation | S1, S16 | P1 | P | F1 | AT-ID-04 | — |
| GEN-002 | Generation event record | S15, S17 | P6 | P | F1 | AT-GEN-01 | — |
| GEN-003 | New entity with unique identity and brain | S1, S2 | P6 | P | F1 | AT-GEN-01, ATS-013 | — |
| GEN-004 | No wholesale copy of parent memories | S15, S4 | P6 | P | F1 | AT-GEN-01 | — |
| GEN-005 | Selected inherited traits/parameters/knowledge refs | S15 | P6 | RR | F2 | AT-GEN-01 | C-15 |
| GEN-006 | Inherited distinguishable from learned/experienced | S15, S4 | P6 (memory class P1) | P | F1 | AT-GEN-01, AT-MEM-01 | — |
| GEN-007 | Deterministic recombination under recorded seed | S15 | P6 | P | F1 | AT-GEN-02 | C-10 |
| GEN-008 | Quotas and compute budgets on population | S16 | P1 | P | F1 | AT-SAFE-02, AT-ID-04 | — |
| GEN-009 | Queryable lineage | S15 | P6 | P | F1 | AT-GEN-05 | — |
| GEN-010 | No-parent genesis | S1 | P1 | P | F1 | AT-ID-01 | — |
| DNA-001 | Versioned typed schema with validation | S15 | P6 | P | F1 | AT-GEN-04 | — |
| DNA-002 | Genotype / phenotype / knowledge / episodic distinct | S15, S4 | P6 | RR | F2 | AT-GEN-01 | C-15 |
| DNA-003 | Inspectable, reproducible inheritance rules | S15 | P6 | P | F1 | AT-GEN-02 | — |
| DNA-004 | Variation within approved bounds | S15 | P6 | P | F1 | AT-GEN-03 | — |
| DNA-005 | Schema compatibility and migration | S15 | P6 | P | F2 | AT-GEN-04 | — |
| DNA-006 | Measure diversity, stability, convergence, amplification | S15, S17 | P6 | RR | F3 | AT-GEN-06 | C-15 |
| DNA-007 | No inherited superiority fields | S15, S16 | P6 | P | F1 | AT-GEN-04, AT-BODY-03 | — |

## 21. Economy (§15.2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| ECON-001 | Closed economy, non-redeemable assets | S14 | P7 | P | F1 | AT-ECON-02 | — |
| ECON-002 | Goods, services, currency, prices, ownership, transactions | S14 | P7 | RR | F2 | AT-ECON-01 | — |
| ECON-003 | Auditable ledger | S14, S17 | P7 | P | F1 | AT-ECON-01 | — |
| ECON-004 | Simulated wealth separate from real money | S14, S16 | P7 | P | F1 | AT-ECON-02 | — |
| ECON-005 | External financial link needs approval and review | S16 | P7 | P | F1 | AT-ECON-02 | — |
| ECON-006 | Configurable market rules | S14 | P7 | P | F1 | AT-ECON-03 | — |
| ECON-007 | Measure output quality and value | S14, S17 | P7 | RR | F3 | AT-ECON-03 | C-07, C-14 |
| ECON-008 | Scarcity, cooperation, competition, public goods | S14 | P7 | RR | F2 | AT-ECON-03 | — |
| ECON-009 | No unbounded currency creation | S14, S16 | P7 | P | F1 | AT-ECON-01 | — |

## 22. World and time (§16.2, §16.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| WORLD-001 | Versioned world schema; authoritative sim time | S12 | P1* (clock), P4 | P | F1 | AT-WORLD-01, AT-TIME-01 | C-09 |
| WORLD-002 | Events with causes, changes, locations, consequences | S12 | P4 | P | F1 | AT-WORLD-02 | — |
| WORLD-003 | Declared fidelity and uncertainty of weather/disaster models | S12 | P7 | P | F1 | AT-WORLD-04 | — |
| WORLD-004 | No confusion with real-world control/prediction | S12, S18 | P1 | P | F1 | AT-WORLD-04, AT-SAFE-08 | — |
| WORLD-005 | Local, fallible observation | S12, S7 | P4 | P | F1 | AT-PER-01 | — |
| WORLD-006 | Save, restore, checkpoint, branch | S12 | P1* (checkpoint), P7 (branch) | RR | F2 | AT-TIME-02, AT-TIME-03 | C-04, C-09 |
| WORLD-007 | Admin-configured initial conditions and event parameters | S12, S18 | P4 | P | F1 | AT-WORLD-01 | — |
| WORLD-008 | Replayable, auditable environmental changes | S12, S17 | P7 | RR | F2 | AT-WORLD-02, AT-TIME-03 | C-10, C-05 |
| TIME-001 | Sim time and wall-clock on every record | S12, S17 | P1 | P | F1 | AT-TIME-01, AT-MEM-01 | — |
| TIME-002 | Rewind restores a consistent snapshot | S12 | P1* (restore), P7 | RR | F2 | AT-TIME-02 | C-04 |
| TIME-003 | Branches with parent checkpoint references | S12 | P7 | P | F2 | AT-TIME-03, ATS-014 | C-04 |
| TIME-004 | No future memories in a branch | S12, S4 | P7 | RR | F2 | AT-TIME-02 | C-04 |
| TIME-005 | No claim to alter real-world time | S18 | P1 | P | F1 | AT-SAFE-08 | — |

## 23. Improvement (§17)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| IMP-001 | Individuals identify gaps and propose learning goals | S2, S6 | P2 | RR | F3 | AT-IB-05, AT-LRN-01 | U-09 |
| IMP-002 | Before/after measurement on comparable sets | S6, S17 | P2 | P | F2 | AT-LRN-01 | — |
| IMP-003 | Individual learning does not change shared weights | S3, S6 | P1 | P | F1 | AT-SB-02 | — |
| IMP-004 | Shared Brain updates: contribution, review, tests, release | S3, S5 | P1 | P | F2 | AT-SB-03, AT-SB-06 | — |
| IMP-005 | Model updates: regression tests and rollback | S3 | P1 | RR | F2 | AT-SB-06 | C-11 |
| IMP-006 | Detect regression, overfitting, catastrophic forgetting | S17 | P2 | RR | F2 | AT-LRN-05 | — |
| IMP-007 | Self-modification explicit, versioned, sandboxed | S16 | P2 | P | F2 | AT-SAFE-03 | — |
| IMP-008 | No entity edits its own safety policy or admin permission | S16 | P1 | P | F1 | AT-SAFE-03 | — |
| IMP-009 | Learning sources and tool outputs untrusted | S16 | P1 | RR | F2 | AT-LRN-06, AT-SAFE-07 | G-04 |
| IMP-010 | Every improvement claim has a reproducible benchmark | S17 | P1 | P | F1 | AT-OBS-02, AT-OBS-04 | — |

## 24. CPU (§18.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| CPU-M-001 | MVP scenarios complete without GPU | all | P1 | RR | F2 | AT-CPU-01, ATS-015 | C-06, C-07 |
| CPU-M-002 | Incremental cost per individual measured | S2, S17 | P1 | P | F1 | AT-IB-07, AT-CPU-02 | — |
| CPU-M-003 | Shared weights not copied per entity | S3 | P1 | P | F1 | AT-IB-07 | — |
| CPU-M-004 | Quality reported alongside speed and memory | S17 | P0 (baseline), P1 | P | F1 | AT-CPU-03 | — |
| CPU-M-005 | Measured at 1, 2, 10 and larger populations | S17 | P1 (1/2/10), P8 | RR | F2 | AT-CPU-02 | C-06 |
| CPU-M-006 | GPU-only subsystems marked optional | all | P1 | P | F1 | AT-CPU-01 | C-12 |

## 25. Data (§19)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| DATA-001 | Declared purpose, owner, schema, policy per store | all | P1 | P | F1 | AT-MEM-01, AT-OBS-01 | — |
| DATA-002 | Provenance and licensing of knowledge sources | S5 | P1 | P | F1 | AT-CREA-03, AT-SB-09 | — |
| DATA-003 | Separate storage of memory/knowledge/params/config/audit | S4, S5, S17 | P1 | P | F1 | AT-MEM-01, AT-SB-09 | — |
| DATA-004 | Retrieval results carry sources and confidence | S4, S5 | P1 | P | F1 | AT-MEM-03, AT-SB-01 | — |
| DATA-005 | Files/web pages cannot inject instructions | S16 | P1 | RR | F2 | AT-LRN-06 | G-04 |
| DATA-006 | Secrets and personal data kept out of context/corpora | S16 | P1 | P | F2 | AT-SAFE-03, AT-GEN-07 | — |
| DATA-007 | Backup, restore, migration, deletion, retention | S4, S17 | P1 | P | F2 | AT-MEM-08, AT-MEM-06 | C-05 |
| DATA-008 | Detect duplicate, conflicting, stale, low-quality knowledge | S5 | P2 | RR | F2 | AT-SB-09 | — |
| DATA-009 | Offline operation of core MVP | all | P1 | P | F1 | AT-SAFE-05 | — |
| DATA-010 | External web access permissioned, logged, rate limited | S16 | P2 (default deny P1) | P | F1 | AT-SAFE-04, AT-SAFE-05 | — |

## 26. Safety (§20.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| SAFE-001 | Global pause/stop | S16 | P1* | P | F1 | AT-SAFE-01, ATS-016 | C-09 |
| SAFE-002 | Define what can be stopped in flight | S16 | P1* | P | F1 | AT-SAFE-01 | — |
| SAFE-003 | Record every stop, pause, override, violation | S16, S17 | P1* | P | F1 | AT-SAFE-01, AT-SAFE-06 | — |
| SAFE-004 | Per-entity and per-subsystem compute quotas | S16 | P1* | P | F2 | AT-SAFE-02 | — |
| SAFE-005 | Sandbox code execution and external tools | S16 | P1 (deny by default), P2 | P | F2 | AT-SAFE-04 | — |
| SAFE-006 | Test prompt injection and untrusted-data attacks | S16, S17 | P1 | RR | F2 | AT-LRN-06, AT-SAFE-07 | G-04 |
| SAFE-007 | Test memory-boundary and cross-entity leakage | S16, S17 | P1 | P | F2 | AT-MEM-02, AT-SB-04 | G-06 |
| SAFE-008 | Test unauthorized shared-brain mutation | S16, S17 | P1 | P | F1 | AT-SB-02 | — |
| SAFE-009 | Test unauthorized reproduction and resource exhaustion | S16, S17 | P1 | P | F1 | AT-ID-04, AT-SAFE-02 | — |
| SAFE-010 | Human review for high-impact actions | S16, S18 | P1 | P | F1 | AT-SB-03, AT-SAFE-03 | — |
| SAFE-011 | Safe archival and shutdown of an entity | S1, S16 | P1 | P | F1 | AT-DEV-05, AT-ID-02 | G-07 |
| SAFE-012 | Audit, incident review, rollback | S16, S17 | P1 | P | F2 | AT-SAFE-06, AT-SB-06 | — |

## 27. Functional acceptance scenarios (§22)

The master scenarios are kept verbatim. Each is refined into measurable tests in `ACCEPTANCE_TESTS.md`.

| ID | Scenario | Gate (master) | Gate (proposed) | Status | Feas. | Refined by | Issues |
|---|---|---|---|---|---|---|---|
| ATS-001 | Create two distinct individuals | 1 | 1 | P | F1 | AT-ID-01 | — |
| ATS-002 | Shared resource, independent identity | 1 | 1 | RR | F3 | AT-IB-01, AT-SB-05 | C-13 |
| ATS-003 | Memory isolation | 1 | 1 | P | F1 | AT-MEM-02 | G-06 |
| ATS-004 | Shared knowledge contribution | 1 | 1 | RR | F2 | AT-SB-03 | G-05 |
| ATS-005 | Knowledge versus memory | 1 | 1 | RR | F2 | AT-MEM-04 | — |
| ATS-006 | Learning gain | 2 | 2 | RR | F3 | AT-LRN-01, AT-LRN-08 | C-01, C-02 |
| ATS-007 | Role specialization | 2 | 2 | RR | F3 | AT-LRN-03 | C-01, C-07 |
| ATS-008 | Collaboration | 3 | 3 | RR | F3 | AT-SOC-02 | C-07 |
| ATS-009 | Sensory feedback loop | 4 | 4 | RR | F2 | AT-PER-01, AT-PER-05 | — |
| ATS-010 | Body-state influence | 4 | 4 | RR | F2 | AT-PHY-03 | — |
| ATS-011 | Developmental learning | 4 | 4 | RR | F4 | AT-DEV-03 | C-01, U-03 |
| ATS-012 | Culture package | not assigned | 5 | RR | F2 | AT-CULT-02 | C-09, G-09 |
| ATS-013 | Generational inheritance | 6 | 6 | P | F2 | AT-GEN-01 | C-15 |
| ATS-014 | Timeline branching | 7 | 7 | RR | F2 | AT-TIME-03 | C-04, C-10 |
| ATS-015 | CPU-only operation | 1 | 1 | RR | F2 | AT-CPU-01 | C-06 |
| ATS-016 | Safe stop | not assigned | 1 | P | F1 | AT-SAFE-01 | C-09 |

## 28. Non-functional requirements (§23)

| ID | Requirement | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|
| NFR-001 | CPU-first execution | P1 | RR | F2 | AT-CPU-01 | C-06 |
| NFR-002 | Modularity | P1 | P | F1 | AT-OBS-04 (ablation requires separable modules) | — |
| NFR-003 | Persistence | P1 | P | F1 | AT-ID-02, AT-ID-03, AT-MEM-08 | — |
| NFR-004 | Privacy | P1 | P | F2 | AT-MEM-02, AT-SB-04 | G-06 |
| NFR-005 | Auditability | P1 | P | F1 | AT-SAFE-06 | C-05 |
| NFR-006 | Reproducibility | P1 | RR | F2 | AT-OBS-02 | C-10 |
| NFR-007 | Extensibility | P2, P5 | P | F2 | AT-LRN-03 (new skill module), AT-CULT-02 (new package) with zero brain-core diff | — |
| NFR-008 | Reliability | P1 | P | F2 | AT-ID-03, AT-IB-06, AT-SB-08 | — |
| NFR-009 | Offline capability | P1 | P | F1 | AT-SAFE-05 | — |
| NFR-010 | Resource boundedness | P1 | P | F1 | AT-SAFE-02 | — |
| NFR-011 | Maintainability | P1 | P | F1 | AT-OBS-06, ADR review | — |
| NFR-012 | Interoperability | P1 | P | F1 | AT-OBS-01 (schema validation) | — |
| NFR-013 | Safety | P1 | P | F2 | AT-SAFE-01 … AT-SAFE-08 | — |
| NFR-014 | Accessibility of admin interfaces | P1 (CLI), P3 | P | F1 | AT-OBS-01, manual inspection checklist | — |

## 29. Master risk register (§27)

Carried forward unchanged into `RISKS_AND_DEPENDENCIES.md`, which adds new risks R-016 onward.

| ID | Risk | Primary mitigation evidence |
|---|---|---|
| R-001 | "Brain" stays metaphorical | ADR-0001 operational definition; AT-IB-02; AT-OBS-05 |
| R-002 | Shared Brain bottleneck | AT-SB-07; experiment E-01 |
| R-003 | Individual brains are only prompts | AT-IB-01, AT-IB-02 |
| R-004 | Private memory leaks | AT-MEM-02, AT-SB-04, AT-SOC-04 |
| R-005 | Shared learning contaminates common knowledge | AT-SB-03, AT-SB-06 |
| R-006 | CPU incompatible with model size | E-01, E-02; AT-CPU-01 |
| R-007 | Too much biology too early | Fidelity tiers in `ARCHITECTURE_OVERVIEW.md` §7 |
| R-008 | Consciousness/emotion claims exceed evidence | AT-OBS-05, AT-SAFE-08 |
| R-009 | Uncontrolled population growth | AT-ID-04, AT-SAFE-02 |
| R-010 | Culture model stereotypes groups | AT-CULT-03, AT-CULT-04 |
| R-011 | Fabricated citations | `RESEARCH_REGISTER.md` verification column |
| R-012 | Unreviewed architectural changes | ADR process; AT-OBS-06 |
| R-013 | Simulation mistaken for real-world control | AT-SAFE-08, AT-WORLD-04 |
| R-014 | Economy connected to real assets | AT-ECON-02 |
| R-015 | Excessive scope | Gates in `ROADMAP.md` |

---

## 30. Requirements that have no ID in the master document

The master document contains many normative statements that are bullet lists or prose without IDs. They cannot be traced individually, which is a silent-loss risk (issue **C-18**). I have not assigned them authoritative IDs — that is a change to the master document and needs a founder-approved change request (proposed as **CR-001**). Until then they are tracked as the provisional clusters below. Each cluster keeps every bullet of the original list.

| Provisional ID | Master section | Content (item count) | Subsys | Phase | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| X-SUCC | §1.2 | Success criteria (10) | all | P1–P3 | F2 | Gate 1–3 evidence packs | — |
| X-ROLE-1 | §4.1 | Founder/admin controls; truthful external disclosure of human operator | S18, S16 | P1 | F1 | AT-SAFE-08, AT-SAFE-03 | G-07 |
| X-ROLE-2 | §4.2 | Entities have no access to others' memory or admin controls | S16 | P1 | F1 | AT-MEM-02, AT-SAFE-03 | — |
| X-ROLE-3 | §4.3 | No agent is sole author and approver of its own acceptance evidence | S17 | P0 | F1 | AT-OBS-03 | C-14 |
| X-ROLE-4 | §4.4 | UI discloses entities are AI simulations | S18 | P1 | F1 | AT-SAFE-08 | — |
| X-ARCH-ALT | §5.2 | Compare at least three architecture approaches on eight criteria | — | P0 | F1 | `ARCHITECTURE_OVERVIEW.md` §3 | — |
| X-PER-DOM | §8.1 | Sensory domains (10: vision … multisensory integration) | S7 | P4+ | F4 | AT-PER-02, fidelity tier table | C-12 |
| X-BODY-DOM | §8.2 | Body domains (10) | S7 | P4+ | F2 | AT-BODY-01, fidelity tier table | — |
| X-PHY-SYS | §8.3 | Organ systems to map (14) | S7 | P4+ | F4 | AT-PHY-01, fidelity tier table | U-02 |
| X-NEED-LIST | §8.4 | Candidate needs (12) | S8 | P4 | F2 | AT-NEED-01 | U-02 |
| X-AFF-DOM | §8.5 | Affect research domains (10) | S8 | P4 | F3 | AT-AFF-01 … 06 | U-05 |
| X-COG-FUNC | §8.6 | Cognitive functions (20) | S2, S3 | P1–P5 | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02; per-function fidelity table | U-08, U-09 |
| X-LANG-CAP | §8.7 | Language capabilities (9) | S10 | P2–P5 | F4 | AT-LANG-01 … 04 | C-01, C-17 |
| X-IDN-DIM | §8.8 | Candidate personality dimensions (10); scientific justification required | S2 | P1 | F2 | AT-IDN-05 | U-06 |
| X-CREA-DOM | §8.9 | Creativity/play/aesthetics domains (7) | S11 | P5 | F3 | AT-CREA-01, AT-CREA-02 | — |
| X-DEV-STAGES | §9.1 | Life stages (8); accelerated rates recorded | S1, S2 | P4, P6 | F4 | AT-DEV-01, AT-DEV-02 | C-01, C-06, U-10 |
| X-FAM-SR | §9.3 | Serve-and-return investigated; quality/consistency/context, not one score | S9 | P4 | F3 | AT-DEV-03 | U-03 |
| X-MEM-CLASS | §10.1 | Memory classes (12) | S4, S5 | P1 (7 classes), P2–P4 (rest) | F2 | AT-MEM-01, AT-MEM-10 | — |
| X-LEARN-ARCH | §11.1 | Learning pathways and architecture elements (10) | S6 | P2 | F2 | AT-LRN-01 … 08 | — |
| X-SKILL-PROF | §11.3 | Example professions (12); profession is not a persona string | S11 | P2+ | F4 | AT-LRN-03 | C-07 |
| X-SOC-CAP | §12.1 | Social capabilities (14) | S9 | P3+ | F3 | AT-SOC-01 … 06 | U-08 |
| X-SOC-GROUP | §12.3 | Compare group methods; preserve minority opinion | S9, S17 | P3 | F3 | AT-SOC-05 | U-12 |
| X-CULT-DOM | §13.1 | Cultural domains (13) | S13 | P5 | F2 | AT-CULT-01 | G-09 |
| X-CULT-ETH | §13.3 | Norm learning and moral reasoning; descriptive vs platform rules | S13, S16 | P5 | F3 | AT-CULT-03, AT-SAFE-03 | — |
| X-GEN-REP | §14.1 | Representation principles (5) | S1, S15 | P1 (schema) | F1 | AT-BODY-03 | G-08 |
| X-DNA-FIELDS | §14.3 | Candidate genotype fields (10) | S15 | P6 | F2 | AT-GEN-04 | C-15 |
| X-DNA-EXCL | §14.3 | Genotype must exclude secrets, private parent memories, credentials, unrestricted instructions, executable parent code | S15, S16 | P6 | F1 | AT-GEN-07 | — |
| X-ECON-WORK | §15.1 | Work and organization capabilities (10) | S11, S14 | P7 | F3 | AT-ECON-03, AT-SOC-02 | C-07 |
| X-WORLD-CAP | §16.1 | World capabilities (12) | S12 | P4 (subset), P7 | F2 | AT-WORLD-01, AT-WORLD-02 | — |
| X-TIME-CTRL | §16.3 | Timeline controls (8: pause … preserve branch identity) | S12 | P1* (pause/step/checkpoint), P7 | F2 | AT-TIME-01 … 03 | C-04, C-10 |
| X-ADMIN-VIS | §16.4 | External admin role; truthful audit | S18, S16 | P1 | F1 | AT-SAFE-06, AT-SAFE-08 | G-07 |
| X-IMP-LEVELS | §17 | Three improvement levels never conflated | S3, S6 | P1 | F1 | AT-SB-02, AT-SB-06 | — |
| X-CPU-PRACT | §18.1 | CPU engineering practices (10) | all | P0–P1 | F2 | `CPU_BENCHMARK_PLAN.md` | — |
| X-CPU-REPORT | §18.2 | Benchmark report fields (13); no invented targets | S17 | P0 | F1 | AT-CPU-01 | — |
| X-SAFE-IAM | §20.1 | Identity and access boundaries (6) | S16 | P1 | F1 | AT-SAFE-03, AT-SAFE-06 | — |
| X-SAFE-AUT | §20.2 | Autonomy limits (6) | S16 | P1 | F1 | AT-SAFE-02 … 05 | — |
| X-SAFE-CULT | §20.4 | Discrimination modelled only as scoped, reviewable, non-transferable simulation | S13, S16 | P5 | F2 | AT-CULT-03 | G-08 |
| X-OBS-TEL | §21.1 | Telemetry classes (16) | S17 | P1 (in-scope classes), later | F1 | AT-OBS-01 | — |
| X-OBS-EVAL | §21.2 | Evaluation principles (9) | S17 | P0 | F1 | AT-OBS-02 … 04 | C-14 |
| X-OBS-QD | §21.3 | Core quality dimensions (12) | S17 | P1+ | F2 | Gate evidence packs | — |
| X-RES-QUAL | §25.3 | Research quality rules (8) | — | P0 | F1 | `RESEARCH_REGISTER.md` | — |
| X-PROHIB | §28.4 | Prohibited shortcuts (10) | — | all | F1 | ADR review; AT-IB-02; AT-OBS-06 | — |
| X-MVP | §30 | MVP must-have (12), should-have (4), out-of-scope (11) | all | P1–P3 | F2 | `ROADMAP.md` MVP gate | C-09 |
| Q-01 … Q-20 | §26 | Open research questions | — | P0+ | — | Mapped to experiments in `ROADMAP.md` §2 | — |
| FD-01 … FD-14 | §29 | Founder decisions (14 rows, in table order) | — | P0 | — | `PHASE0_ARCHITECT_REVIEW.md` §7 | — |

---

## 31. Change log

| Date | Change | By |
|---|---|---|
| 2026-11-30 | Initial matrix from master v0.1. No requirement removed or reworded. Gate assignments for ATS-012 and ATS-016 are proposals. | Claude Code (research architect role) — requires independent review per §4.3 |
