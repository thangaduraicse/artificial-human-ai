# Requirements Traceability Matrix (RTM)

**Document ID:** AHAP-RTM-001 · **Version:** 0.3 (reconciled with master v0.3 and founder decisions FD-001 … FD-012) · **Date:** 2026-11-30
**Baseline:** `docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md` v0.3 (AHAP-MASTER-REQ-001)
**Architecture (founder decision D4):** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Status:** Draft for founder review. Nothing in this matrix is Approved, Designed, Implemented or Verified.

Every numbered requirement in the master document has exactly one row here. No requirement has been removed, merged or reworded; the "Requirement" column is an abridged pointer, and the master document remains the authoritative text.

## Legend

| Column | Meaning |
|---|---|
| Subsys | Subsystem from master §5.1: S1 lifecycle/identity · S2 individual brain · S3 Shared Brain runtime/governance · S4 individual memory · S5 shared knowledge/capability repo · S6 learning/assessment · S7 body/sensory/action · S8 needs/affect · S9 social · S10 language · S11 skills/work · S12 world · S13 culture/institutions · S14 economy · S15 genotype/lineage · S16 safety/policy · S17 evaluation/audit/observability · S18 admin/UI |
| Phase | Phase in which the requirement is first verified (proposed in `docs/ROADMAP.md`). "P1*" marks a requirement verified earlier than the master roadmap implies, under the roadmap changes the founder approved (FD-002). |
| Status | Appendix A vocabulary. **P** = Proposed, **RR** = Research required. |
| Feas. | **F1** ordinary engineering · **F2** feasible, needs design decision and benchmark · **F3** real research risk, an experiment may fail · **F4** feasible only at reduced fidelity or after the founder resolves the cited issue |
| Verification | Test IDs in `requirements/acceptance-tests/ACCEPTANCE_TESTS.md` (AT-…) and master scenarios (ATS-…) |
| Issues | C-nn contradiction / U-nn unsupported assumption / G-nn gap, all defined in `docs/reviews/PHASE0_ARCHITECT_REVIEW.md` |

Coverage check (run from the repository root; prints nothing when every master ID has a row here and every additional row is a founder-decision requirement):

```bash
P='\b[A-Z][A-Z-]*-[0-9]{3}\b'
# 1. every master ID has a row; 2. every other row is a founder-decision requirement (FDR-)
comm -23 \
  <(grep -oE "$P" docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md | grep -vE '^(AHAP|FD)-' | sort -u) \
  <(grep -oE "^\| [A-Z][A-Z-]*-[0-9]{3} " docs/REQUIREMENTS_TRACEABILITY.md | tr -d '| ' | sort -u)
comm -13 \
  <(grep -oE "$P" docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md | grep -vE '^(AHAP|FD)-' | sort -u) \
  <(grep -oE "^\| [A-Z][A-Z-]*-[0-9]{3} " docs/REQUIREMENTS_TRACEABILITY.md | tr -d '| ' | sort -u) | grep -v '^FDR-'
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
| COG-006 | Compare cognitive architecture approaches | — | P0 | P | F1 | `docs/ARCHITECTURE_OVERVIEW.md` §2–§3 | — |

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
| LEARN-002 | Knowledge vs skill measured separately | S6 | P2 | P | F2 | AT-LRN-01, AT-LRN-09 | — |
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

The master scenarios are kept verbatim. Each is refined into measurable tests in `requirements/acceptance-tests/ACCEPTANCE_TESTS.md`.

| ID | Scenario | Gate (master) | Gate (approved, FD-002) | Status | Feas. | Refined by | Issues |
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

Carried forward unchanged into `docs/RISKS_AND_DEPENDENCIES.md`, which adds new risks R-016 onward.

| ID | Risk | Primary mitigation evidence |
|---|---|---|
| R-001 | "Brain" stays metaphorical | ADR-0001 operational definition; AT-IB-02; AT-OBS-05 |
| R-002 | Shared Brain bottleneck | AT-SB-07; experiment E-01 |
| R-003 | Individual brains are only prompts | AT-IB-01, AT-IB-02 |
| R-004 | Private memory leaks | AT-MEM-02, AT-SB-04, AT-SOC-04 |
| R-005 | Shared learning contaminates common knowledge | AT-SB-03, AT-SB-06 |
| R-006 | CPU incompatible with model size | E-01, E-02; AT-CPU-01 |
| R-007 | Too much biology too early | Fidelity tiers in `docs/ARCHITECTURE_OVERVIEW.md` §7 |
| R-008 | Consciousness/emotion claims exceed evidence | AT-OBS-05, AT-SAFE-08 |
| R-009 | Uncontrolled population growth | AT-ID-04, AT-SAFE-02 |
| R-010 | Culture model stereotypes groups | AT-CULT-03, AT-CULT-04 |
| R-011 | Fabricated citations | `docs/RESEARCH_REGISTER.md` verification column |
| R-012 | Unreviewed architectural changes | ADR process; AT-OBS-06 |
| R-013 | Simulation mistaken for real-world control | AT-SAFE-08, AT-WORLD-04 |
| R-014 | Economy connected to real assets | AT-ECON-02 |
| R-015 | Excessive scope | Gates in `docs/ROADMAP.md` |

---

## 30. Requirements given IDs in master v0.2 (founder decision D8)

These items were unnumbered lists or prose in master v0.1 and were tracked here as provisional clusters. Master v0.2 gives each an ID. Subsystem, phase, feasibility, verification and issues are assigned per list and inherited by each item; item-level refinement is done when the item's phase is planned.

### Rules for every AI coding and research agent (§0)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| RULE-001 | Read this document before proposing architecture or changing code | — | all | P | F1 | ADR review; AT-OBS-06 | — |
| RULE-002 | Treat the requirements as the founder's intended product direction, not as … | — | all | P | F1 | ADR review; AT-OBS-06 | — |
| RULE-003 | Do not silently delete, reinterpret or weaken a core requirement. Record co… | — | all | P | F1 | ADR review; AT-OBS-06 | — |
| RULE-004 | Separate known science, engineering hypotheses, product choices, and specul… | — | all | P | F1 | ADR review; AT-OBS-06 | — |
| RULE-005 | Do not claim that a simulation has human consciousness, feelings, biologica… | — | all | P | F1 | ADR review; AT-OBS-06 | — |
| RULE-006 | Do not begin implementation of a major subsystem until its requirements, ac… | — | all | P | F1 | ADR review; AT-OBS-06 | — |
| RULE-007 | Prefer small, testable experiments over a large speculative build | — | all | P | F1 | ADR review; AT-OBS-06 | — |
| RULE-008 | Every implementation task must reference one or more requirement IDs from t… | — | all | P | F1 | ADR review; AT-OBS-06 | — |
| RULE-009 | Record decisions in Architecture Decision Records (ADRs). Do not let an age… | — | all | P | F1 | ADR review; AT-OBS-06 | — |
| RULE-010 | Preserve individual identity, private memory and the distinction between in… | — | all | P | F1 | ADR review; AT-OBS-06 | — |
| RULE-011 | Build for local CPU execution first. GPU acceleration may be optional, but … | — | all | P | F1 | ADR review; AT-OBS-06 | — |
| RULE-012 | Use source citations for scientific claims. Verify that a cited paper exist… | — | all | P | F1 | ADR review; AT-OBS-06 | — |

### Success criteria (§1.2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| SUCC-001 | an AI individual is more than a prompt, persona file, role label or statele… | all | P1–P3 | P | F2 | Gate 1–3 evidence packs | — |
| SUCC-002 | each individual has persistent state and a distinct cognitive process | all | P1–P3 | P | F2 | Gate 1–3 evidence packs | — |
| SUCC-003 | multiple individuals use the same logical shared brain without becoming cop… | all | P1–P3 | P | F2 | Gate 1–3 evidence packs | — |
| SUCC-004 | private memories remain private unless an explicit sharing rule authorizes … | all | P1–P3 | P | F2 | Gate 1–3 evidence packs | — |
| SUCC-005 | learning changes an individual's demonstrated capability in measurable ways | all | P1–P3 | P | F2 | Gate 1–3 evidence packs | — |
| SUCC-006 | selected, validated knowledge can be promoted to the shared brain without c… | all | P1–P3 | P | F2 | Gate 1–3 evidence packs | — |
| SUCC-007 | individuals can perceive and act in a simulated environment through a body/… | all | P1–P3 | P | F2 | Gate 1–3 evidence packs | — |
| SUCC-008 | the system records provenance, decisions, learning, inheritance and world e… | all | P1–P3 | P | F2 | Gate 1–3 evidence packs | — |
| SUCC-009 | the whole core can run on declared CPU hardware within measured resource li… | all | P1–P3 | P | F2 | Gate 1–3 evidence packs | — |
| SUCC-010 | the platform can be extended without rewriting the entire system for every … | all | P1–P3 | P | F2 | Gate 1–3 evidence packs | — |

### Sensory domains (§8.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| PERD-001 | Vision: objects, scenes, colour, shape, depth, motion, faces as categories,… | S7 | P4+ | RR | F4 | AT-PER-02; fidelity tiers | C-12 |
| PERD-002 | Hearing: sound events, speech, speaker separation, prosody, rhythm, music a… | S7 | P4+ | RR | F4 | AT-PER-02; fidelity tiers | C-12 |
| PERD-003 | Touch: contact, pressure, texture, vibration, temperature and pain-like pro… | S7 | P4+ | RR | F4 | AT-PER-02; fidelity tiers | C-12 |
| PERD-004 | Taste and smell: simulated chemical/sensory categories, food preferences an… | S7 | P4+ | RR | F4 | AT-PER-02; fidelity tiers | C-12 |
| PERD-005 | Proprioception: body-part position and movement state | S7 | P4+ | RR | F4 | AT-PER-02; fidelity tiers | C-12 |
| PERD-006 | Vestibular sense: balance, acceleration, orientation and motion | S7 | P4+ | RR | F4 | AT-PER-02; fidelity tiers | C-12 |
| PERD-007 | Interoception: internal body signals such as hunger, thirst, fatigue, heart… | S7 | P4+ | RR | F4 | AT-PER-02; fidelity tiers | C-12 |
| PERD-008 | Nociception: a protective damage/threat signal; do not equate a simulated s… | S7 | P4+ | RR | F4 | AT-PER-02; fidelity tiers | C-12 |
| PERD-009 | Thermosensation: external and internal temperature state | S7 | P4+ | RR | F4 | AT-PER-02; fidelity tiers | C-12 |
| PERD-010 | Multisensory integration: combine signals from multiple modalities and reso… | S7 | P4+ | RR | F4 | AT-PER-02; fidelity tiers | C-12 |

### Body domains (§8.2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| BODYD-001 | body schema and body ownership representation | S7 | P4+ | P | F2 | AT-BODY-01; fidelity tiers | — |
| BODYD-002 | body parts, posture, movement and coordination | S7 | P4+ | P | F2 | AT-BODY-01; fidelity tiers | — |
| BODYD-003 | energy, hydration, nutrition and temperature state | S7 | P4+ | P | F2 | AT-BODY-01; fidelity tiers | — |
| BODYD-004 | fatigue, rest and sleep pressure | S7 | P4+ | P | F2 | AT-BODY-01; fidelity tiers | — |
| BODYD-005 | injury, discomfort and recovery | S7 | P4+ | P | F2 | AT-BODY-01; fidelity tiers | — |
| BODYD-006 | physical capability, strength, dexterity and mobility | S7 | P4+ | P | F2 | AT-BODY-01; fidelity tiers | — |
| BODYD-007 | age-related body parameters | S7 | P4+ | P | F2 | AT-BODY-01; fidelity tiers | — |
| BODYD-008 | biological sex-related anatomy only where relevant to an explicitly chosen … | S7 | P4+ | P | F2 | AT-BODY-01; fidelity tiers | — |
| BODYD-009 | reproductive physiology only within a controlled, non-explicit, simulation-… | S7 | P4+ | P | F2 | AT-BODY-01; fidelity tiers | — |
| BODYD-010 | disability, injury, aging and variation as legitimate body states, not as c… | S7 | P4+ | P | F2 | AT-BODY-01; fidelity tiers | — |

### Physiological systems to map (§8.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| PHYS-001 | nervous system and autonomic regulation | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |
| PHYS-002 | cardiovascular and circulatory system | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |
| PHYS-003 | respiratory system | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |
| PHYS-004 | digestive system and gut-brain signalling | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |
| PHYS-005 | endocrine and hormonal regulation | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |
| PHYS-006 | immune and inflammatory response | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |
| PHYS-007 | musculoskeletal system | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |
| PHYS-008 | integumentary system (skin, protection and temperature) | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |
| PHYS-009 | renal/urinary system and fluid balance | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |
| PHYS-010 | reproductive system, if included in a clearly defined and appropriately gov… | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |
| PHYS-011 | sleep/circadian regulation, sleep stages and rest | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |
| PHYS-012 | metabolic and energy regulation | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |
| PHYS-013 | health, illness, injury, recovery and disability states | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |
| PHYS-014 | dreams and offline mentation as an optional research simulation, not as pro… | S7 | P4+ | RR | F4 | AT-PHY-01; fidelity tiers | U-02 |

### Candidate needs (§8.4)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| NEEDL-001 | energy and rest | S8 | P4 | P | F2 | AT-NEED-01 | U-02 |
| NEEDL-002 | food and hydration | S8 | P4 | P | F2 | AT-NEED-01 | U-02 |
| NEEDL-003 | physical safety and protection | S8 | P4 | P | F2 | AT-NEED-01 | U-02 |
| NEEDL-004 | social connection and belonging | S8 | P4 | P | F2 | AT-NEED-01 | U-02 |
| NEEDL-005 | attachment and care | S8 | P4 | P | F2 | AT-NEED-01 | U-02 |
| NEEDL-006 | autonomy and control | S8 | P4 | P | F2 | AT-NEED-01 | U-02 |
| NEEDL-007 | competence and mastery | S8 | P4 | P | F2 | AT-NEED-01 | U-02 |
| NEEDL-008 | curiosity and exploration | S8 | P4 | P | F2 | AT-NEED-01 | U-02 |
| NEEDL-009 | achievement and purpose | S8 | P4 | P | F2 | AT-NEED-01 | U-02 |
| NEEDL-010 | play, novelty and stimulation | S8 | P4 | P | F2 | AT-NEED-01 | U-02 |
| NEEDL-011 | status or recognition as a culturally learned social motive | S8 | P4 | P | F2 | AT-NEED-01 | U-02 |
| NEEDL-012 | privacy and personal boundaries | S8 | P4 | P | F2 | AT-NEED-01 | U-02 |

### Affect research domains (§8.5)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| AFFD-001 | appraisal of events relative to goals, expectations and needs | S8 | P4 | RR | F3 | AT-AFF-01 | U-05 |
| AFFD-002 | valence and arousal-like state variables | S8 | P4 | RR | F3 | AT-AFF-01 | U-05 |
| AFFD-003 | discrete emotion categories where useful | S8 | P4 | RR | F3 | AT-AFF-01 | U-05 |
| AFFD-004 | mood as a slower-changing affective context | S8 | P4 | RR | F3 | AT-AFF-01 | U-05 |
| AFFD-005 | stress and recovery models | S8 | P4 | RR | F3 | AT-AFF-01 | U-05 |
| AFFD-006 | emotion recognition from context, language and behaviour | S8 | P4 | RR | F3 | AT-AFF-01 | U-05 |
| AFFD-007 | emotional expression through text, voice or avatar behaviour | S8 | P4 | RR | F3 | AT-AFF-01 | U-05 |
| AFFD-008 | emotion regulation and reappraisal | S8 | P4 | RR | F3 | AT-AFF-01 | U-05 |
| AFFD-009 | social and cultural modulation of expression | S8 | P4 | RR | F3 | AT-AFF-01 | U-05 |
| AFFD-010 | affective memory tags and emotional learning | S8 | P4 | RR | F3 | AT-AFF-01 | U-05 |

### Cognitive functions (§8.6)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| COGF-001 | perception and categorization | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-002 | selective attention and divided attention | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-003 | working memory and context maintenance | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-004 | learning and retrieval | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-005 | language comprehension and production | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-006 | reasoning (deductive, inductive, abductive and analogical) | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-007 | causal reasoning and counterfactual thinking | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-008 | planning and hierarchical task decomposition | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-009 | decision-making under uncertainty | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-010 | inhibition and impulse control | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-011 | cognitive flexibility and task switching | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-012 | prioritization and time management | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-013 | metacognition (monitoring confidence, errors and knowledge gaps) | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-014 | problem solving and creative recombination | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-015 | mental simulation and imagination | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-016 | spatial reasoning and navigation | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-017 | number, quantity and basic mathematical reasoning | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-018 | social cognition and perspective taking | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-019 | moral and normative reasoning | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |
| COGF-020 | humour, play and curiosity as optional developmental capabilities | S2, S3 | P1–P5 | RR | F3 | AT-IB-03, AT-IB-04, AT-COG-01, AT-COG-02 | U-08, U-09 |

### Language capabilities (§8.7)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| LANGC-001 | multilingual language acquisition and use | S10 | P2–P5 | RR | F4 | AT-LANG-01 | C-01, C-17 |
| LANGC-002 | vocabulary, grammar, semantics and pragmatics | S10 | P2–P5 | RR | F4 | AT-LANG-01 | C-01, C-17 |
| LANGC-003 | conversation turn-taking and conversational repair | S10 | P2–P5 | RR | F4 | AT-LANG-01 | C-01, C-17 |
| LANGC-004 | context, reference and ambiguity resolution | S10 | P2–P5 | RR | F4 | AT-LANG-01 | C-01, C-17 |
| LANGC-005 | gesture, facial expression and body-language simulation where supported | S10 | P2–P5 | RR | F4 | AT-LANG-01 | C-01, C-17 |
| LANGC-006 | vocal prosody and non-verbal sound where audio is enabled | S10 | P2–P5 | RR | F4 | AT-LANG-01 | C-01, C-17 |
| LANGC-007 | reading, writing, storytelling and explanation | S10 | P2–P5 | RR | F4 | AT-LANG-01 | C-01, C-17 |
| LANGC-008 | communication adapted to age-stage, language proficiency, role and audience | S10 | P2–P5 | RR | F4 | AT-LANG-01 | C-01, C-17 |
| LANGC-009 | cultural variation in politeness, address, idiom and conversational norms | S10 | P2–P5 | RR | F4 | AT-LANG-01 | C-01, C-17 |

### Creativity, play and aesthetics (§8.9)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| CREAD-001 | imaginative simulation of possible scenarios | S11 | P5 | RR | F3 | AT-CREA-01, AT-CREA-02 | — |
| CREAD-002 | creative recombination of knowledge | S11 | P5 | RR | F3 | AT-CREA-01, AT-CREA-02 | — |
| CREAD-003 | drawing, visual design, music, rhythm, storytelling and craft | S11 | P5 | RR | F3 | AT-CREA-01, AT-CREA-02 | — |
| CREAD-004 | play as exploration and learning | S11 | P5 | RR | F3 | AT-CREA-01, AT-CREA-02 | — |
| CREAD-005 | humour and metaphor | S11 | P5 | RR | F3 | AT-CREA-01, AT-CREA-02 | — |
| CREAD-006 | aesthetic preferences and cultural learning | S11 | P5 | RR | F3 | AT-CREA-01, AT-CREA-02 | — |
| CREAD-007 | curiosity-driven experiments | S11 | P5 | RR | F3 | AT-CREA-01, AT-CREA-02 | — |

### Life stages (§9.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| STAGE-001 | Genesis / initialization: creation of the entity, identity record, inherite… | S1, S2 | P4, P6 | RR | F4 | AT-DEV-01, AT-DEV-02 | C-01, C-06, U-10 |
| STAGE-002 | Infant-like stage: high dependence on caregivers, sensory exploration, basi… | S1, S2 | P4, P6 | RR | F4 | AT-DEV-01, AT-DEV-02 | C-01, C-06, U-10 |
| STAGE-003 | Toddler-like stage: language emergence, motor exploration, imitation, attac… | S1, S2 | P4, P6 | RR | F4 | AT-DEV-01, AT-DEV-02 | C-01, C-06, U-10 |
| STAGE-004 | Childhood: foundational language, concepts, play, social learning, schoolin… | S1, S2 | P4, P6 | RR | F4 | AT-DEV-01, AT-DEV-02 | C-01, C-06, U-10 |
| STAGE-005 | Adolescence: increasing autonomy, identity exploration, peer influence, adv… | S1, S2 | P4, P6 | RR | F4 | AT-DEV-01, AT-DEV-02 | C-01, C-06, U-10 |
| STAGE-006 | Adulthood: professional specialisation, relationships, work, civic particip… | S1, S2 | P4, P6 | RR | F4 | AT-DEV-01, AT-DEV-02 | C-01, C-06, U-10 |
| STAGE-007 | Later adulthood: changing capabilities, accumulated expertise, mentoring, r… | S1, S2 | P4, P6 | RR | F4 | AT-DEV-01, AT-DEV-02 | C-01, C-06, U-10 |
| STAGE-008 | End of life / archival: controlled termination, legacy preservation and lin… | S1, S2 | P4, P6 | RR | F4 | AT-DEV-01, AT-DEV-02 | C-01, C-06, U-10 |

### Memory classes (§10.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| MEMC-001 | Working memory: limited active information used during current tasks and re… | S4, S5 | P1–P4 | P | F2 | AT-MEM-01, AT-MEM-10 | — |
| MEMC-002 | Episodic memory: event records with time, place, participants, action, outc… | S4, S5 | P1–P4 | P | F2 | AT-MEM-01, AT-MEM-10 | — |
| MEMC-003 | Semantic memory: concepts, facts, relations and general knowledge | S4, S5 | P1–P4 | P | F2 | AT-MEM-01, AT-MEM-10 | — |
| MEMC-004 | Procedural memory: skills, routines and action methods | S4, S5 | P1–P4 | P | F2 | AT-MEM-01, AT-MEM-10 | — |
| MEMC-005 | Autobiographical memory: an organized personal life history linking importa… | S4, S5 | P1–P4 | P | F2 | AT-MEM-01, AT-MEM-10 | — |
| MEMC-006 | Prospective memory: remembered intentions and future commitments | S4, S5 | P1–P4 | P | F2 | AT-MEM-01, AT-MEM-10 | — |
| MEMC-007 | Spatial memory: places, routes, layouts and spatial relations | S4, S5 | P1–P4 | P | F2 | AT-MEM-01, AT-MEM-10 | — |
| MEMC-008 | Social memory: interactions, relationship history and learned social context | S4, S5 | P1–P4 | P | F2 | AT-MEM-01, AT-MEM-10 | — |
| MEMC-009 | Affective memory tags: appraisal or affective context associated with remem… | S4, S5 | P1–P4 | P | F2 | AT-MEM-01, AT-MEM-10 | — |
| MEMC-010 | Sensory traces: selected representations of perceptual input, where retenti… | S4, S5 | P1–P4 | P | F2 | AT-MEM-01, AT-MEM-10 | — |
| MEMC-011 | Source memory: where information came from and how it was acquired | S4, S5 | P1–P4 | P | F2 | AT-MEM-01, AT-MEM-10 | — |
| MEMC-012 | Shared knowledge memory: validated knowledge stored in the Shared Brain, no… | S4, S5 | P1–P4 | P | F2 | AT-MEM-01, AT-MEM-10 | — |

### Learning architecture elements (§11.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| LARCH-001 | curriculum and prerequisite maps | S6 | P2 | P | F2 | AT-LRN-01 | — |
| LARCH-002 | learner assessment and knowledge-gap detection | S6 | P2 | P | F2 | AT-LRN-01 | — |
| LARCH-003 | lesson and task sequencing | S6 | P2 | P | F2 | AT-LRN-01 | — |
| LARCH-004 | active practice and retrieval practice | S6 | P2 | P | F2 | AT-LRN-01 | — |
| LARCH-005 | feedback and correction | S6 | P2 | P | F2 | AT-LRN-01 | — |
| LARCH-006 | mastery criteria | S6 | P2 | P | F2 | AT-LRN-01 | — |
| LARCH-007 | transfer tests to new situations | S6 | P2 | P | F2 | AT-LRN-01 | — |
| LARCH-008 | retention tests after time gaps | S6 | P2 | P | F2 | AT-LRN-01 | — |
| LARCH-009 | skill and knowledge provenance | S6 | P2 | P | F2 | AT-LRN-01 | — |
| LARCH-010 | learning plans and progress tracking | S6 | P2 | P | F2 | AT-LRN-01 | — |

### Example professions (§11.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| PROF-001 | frontend engineer (including React as a specific technical competency) | S11 | P2+ | RR | F4 | AT-LRN-03 | C-07 |
| PROF-002 | backend engineer | S11 | P2+ | RR | F4 | AT-LRN-03 | C-07 |
| PROF-003 | software architect | S11 | P2+ | RR | F4 | AT-LRN-03 | C-07 |
| PROF-004 | UX researcher and UX designer | S11 | P2+ | RR | F4 | AT-LRN-03 | C-07 |
| PROF-005 | visual designer | S11 | P2+ | RR | F4 | AT-LRN-03 | C-07 |
| PROF-006 | data scientist | S11 | P2+ | RR | F4 | AT-LRN-03 | C-07 |
| PROF-007 | researcher | S11 | P2+ | RR | F4 | AT-LRN-03 | C-07 |
| PROF-008 | educator | S11 | P2+ | RR | F4 | AT-LRN-03 | C-07 |
| PROF-009 | accountant | S11 | P2+ | RR | F4 | AT-LRN-03 | C-07 |
| PROF-010 | project manager | S11 | P2+ | RR | F4 | AT-LRN-03 | C-07 |
| PROF-011 | entrepreneur | S11 | P2+ | RR | F4 | AT-LRN-03 | C-07 |
| PROF-012 | operations specialist | S11 | P2+ | RR | F4 | AT-LRN-03 | C-07 |

### Social capabilities (§12.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| SOCC-001 | recognition of individuals and roles | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |
| SOCC-002 | perspective taking and theory-of-mind-like inference, with uncertainty | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |
| SOCC-003 | empathy-like appraisal and supportive response simulation | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |
| SOCC-004 | attachment and relationship development | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |
| SOCC-005 | friendship, family, mentorship and professional relationships | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |
| SOCC-006 | cooperation, task delegation and negotiation | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |
| SOCC-007 | trust formation and trust repair | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |
| SOCC-008 | conflict, disagreement, apology and reconciliation | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |
| SOCC-009 | reciprocity and social obligations | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |
| SOCC-010 | reputation and social learning | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |
| SOCC-011 | group membership and collective identity | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |
| SOCC-012 | teaching and mentoring | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |
| SOCC-013 | social norms and etiquette | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |
| SOCC-014 | privacy, consent and personal boundaries | S9 | P3+ | RR | F3 | AT-SOC-01 | U-08 |

### Cultural domains (§13.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| CULTD-001 | language and dialect | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |
| CULTD-002 | names and naming conventions | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |
| CULTD-003 | family and kinship systems | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |
| CULTD-004 | ceremonies, festivals and life events | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |
| CULTD-005 | food and cuisine | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |
| CULTD-006 | clothing and aesthetics | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |
| CULTD-007 | arts, music, dance and storytelling | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |
| CULTD-008 | etiquette, hospitality and social expectations | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |
| CULTD-009 | education and community practices | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |
| CULTD-010 | religion, spirituality, philosophy and secular worldviews | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |
| CULTD-011 | historical memory and local traditions | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |
| CULTD-012 | law, institutions and governance | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |
| CULTD-013 | caste, class, ethnicity and other historical social stratifications as subj… | S13 | P5 | P | F2 | AT-CULT-01 | G-09 |

### Representation principles (§14.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| REP-001 | Store biological/simulated sex-related traits, gender identity, social pres… | S1, S15 | P1 | P | F1 | AT-BODY-03 | G-08 |
| REP-002 | Make each field configurable and explain its meaning | S1, S15 | P1 | P | F1 | AT-BODY-03 | G-08 |
| REP-003 | Do not infer personality, intelligence, profession, morality or authority f… | S1, S15 | P1 | P | F1 | AT-BODY-03 | G-08 |
| REP-004 | Support variation and future identities without forcing the initial two-ent… | S1, S15 | P1 | P | F1 | AT-BODY-03 | G-08 |
| REP-005 | Keep reproductive simulation separate from social relationship simulation | S1, S15 | P1 | P | F1 | AT-BODY-03 | G-08 |

### Candidate genotype fields (§14.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| DNAF-001 | cognitive architecture version | S15 | P6 | P | F2 | AT-GEN-04 | C-15 |
| DNAF-002 | inherited learning predispositions | S15 | P6 | P | F2 | AT-GEN-04 | C-15 |
| DNAF-003 | initial temperament parameters | S15 | P6 | P | F2 | AT-GEN-04 | C-15 |
| DNAF-004 | selected body configuration parameters | S15 | P6 | P | F2 | AT-GEN-04 | C-15 |
| DNAF-005 | initial sensory configuration | S15 | P6 | P | F2 | AT-GEN-04 | C-15 |
| DNAF-006 | initial language exposure configuration | S15 | P6 | P | F2 | AT-GEN-04 | C-15 |
| DNAF-007 | selected validated inherited knowledge references | S15 | P6 | P | F2 | AT-GEN-04 | C-15 |
| DNAF-008 | family/lineage metadata | S15 | P6 | P | F2 | AT-GEN-04 | C-15 |
| DNAF-009 | developmental environment configuration | S15 | P6 | P | F2 | AT-GEN-04 | C-15 |
| DNAF-010 | allowed mutation or variation bounds | S15 | P6 | P | F2 | AT-GEN-04 | C-15 |

### Work and organization capabilities (§15.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| WORK-001 | project creation and task decomposition | S11, S14 | P7 | RR | F3 | AT-ECON-03, AT-SOC-02 | C-07 |
| WORK-002 | hiring/role assignment within the simulation | S11, S14 | P7 | RR | F3 | AT-ECON-03, AT-SOC-02 | C-07 |
| WORK-003 | job descriptions and competencies | S11, S14 | P7 | RR | F3 | AT-ECON-03, AT-SOC-02 | C-07 |
| WORK-004 | contracts and responsibilities | S11, S14 | P7 | RR | F3 | AT-ECON-03, AT-SOC-02 | C-07 |
| WORK-005 | teamwork, supervision and peer review | S11, S14 | P7 | RR | F3 | AT-ECON-03, AT-SOC-02 | C-07 |
| WORK-006 | quality assurance and delivery | S11, S14 | P7 | RR | F3 | AT-ECON-03, AT-SOC-02 | C-07 |
| WORK-007 | education and career progression | S11, S14 | P7 | RR | F3 | AT-ECON-03, AT-SOC-02 | C-07 |
| WORK-008 | entrepreneurship and organization creation | S11, S14 | P7 | RR | F3 | AT-ECON-03, AT-SOC-02 | C-07 |
| WORK-009 | resource allocation and productivity measures | S11, S14 | P7 | RR | F3 | AT-ECON-03, AT-SOC-02 | C-07 |
| WORK-010 | dispute handling and institutional rules | S11, S14 | P7 | RR | F3 | AT-ECON-03, AT-SOC-02 | C-07 |

### World capabilities (§16.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| WCAP-001 | spatial locations, maps and geometry | S12 | P4, P7 | P | F2 | AT-WORLD-01, AT-WORLD-02 | — |
| WCAP-002 | objects, resources and inventories | S12 | P4, P7 | P | F2 | AT-WORLD-01, AT-WORLD-02 | — |
| WCAP-003 | climate and weather state | S12 | P4, P7 | P | F2 | AT-WORLD-01, AT-WORLD-02 | — |
| WCAP-004 | day/night and seasons | S12 | P4, P7 | P | F2 | AT-WORLD-01, AT-WORLD-02 | — |
| WCAP-005 | terrain, water and ecosystems | S12 | P4, P7 | P | F2 | AT-WORLD-01, AT-WORLD-02 | — |
| WCAP-006 | transport and movement | S12 | P4, P7 | P | F2 | AT-WORLD-01, AT-WORLD-02 | — |
| WCAP-007 | buildings and infrastructure | S12 | P4, P7 | P | F2 | AT-WORLD-01, AT-WORLD-02 | — |
| WCAP-008 | population and communities | S12 | P4, P7 | P | F2 | AT-WORLD-01, AT-WORLD-02 | — |
| WCAP-009 | natural hazards such as earthquakes, floods, storms and fires | S12 | P4, P7 | P | F2 | AT-WORLD-01, AT-WORLD-02 | — |
| WCAP-010 | disease, injury and recovery at an abstract simulation level | S12 | P4, P7 | P | F2 | AT-WORLD-01, AT-WORLD-02 | — |
| WCAP-011 | technology and infrastructure evolution | S12 | P4, P7 | P | F2 | AT-WORLD-01, AT-WORLD-02 | — |
| WCAP-012 | events and causal consequences | S12 | P4, P7 | P | F2 | AT-WORLD-01, AT-WORLD-02 | — |

### Timeline controls (§16.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| TCTL-001 | pause and resume | S12 | P1, P7 | P | F2 | AT-TIME-01, AT-TIME-02, AT-TIME-03 | C-04, C-10 |
| TCTL-002 | advance at normal or accelerated simulation speed | S12 | P1, P7 | P | F2 | AT-TIME-01, AT-TIME-02, AT-TIME-03 | C-04, C-10 |
| TCTL-003 | step through time | S12 | P1, P7 | P | F2 | AT-TIME-01, AT-TIME-02, AT-TIME-03 | C-04, C-10 |
| TCTL-004 | rewind by restoring an earlier checkpoint | S12 | P1, P7 | P | F2 | AT-TIME-01, AT-TIME-02, AT-TIME-03 | C-04, C-10 |
| TCTL-005 | replay a prior event sequence | S12 | P1, P7 | P | F2 | AT-TIME-01, AT-TIME-02, AT-TIME-03 | C-04, C-10 |
| TCTL-006 | branch from a previous state into an alternate timeline | S12 | P1, P7 | P | F2 | AT-TIME-01, AT-TIME-02, AT-TIME-03 | C-04, C-10 |
| TCTL-007 | compare outcomes across branches | S12 | P1, P7 | P | F2 | AT-TIME-01, AT-TIME-02, AT-TIME-03 | C-04, C-10 |
| TCTL-008 | preserve lineage and branch identity | S12 | P1, P7 | P | F2 | AT-TIME-01, AT-TIME-02, AT-TIME-03 | C-04, C-10 |

### Improvement levels (§17)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| IMPL-001 | Individual development: an entity improves its own knowledge and skills | S3, S6 | P1 | P | F1 | AT-SB-02, AT-SB-06 | — |
| IMPL-002 | Shared Brain evolution: validated generalizable knowledge or capabilities a… | S3, S6 | P1 | P | F1 | AT-SB-02, AT-SB-06 | — |
| IMPL-003 | Platform/model evolution: developers update algorithms, model weights, sche… | S3, S6 | P1 | P | F1 | AT-SB-02, AT-SB-06 | — |

### CPU engineering practices (§18.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| CPUP-001 | benchmark CPU-only inference and cognition | all | P0–P1 | P | F2 | `docs/CPU_BASELINE_REPORT.md` | — |
| CPUP-002 | evaluate compact neural models and quantization | all | P0–P1 | P | F2 | `docs/CPU_BASELINE_REPORT.md` | — |
| CPUP-003 | measure resident memory, peak memory, latency, throughput and energy where … | all | P0–P1 | P | F2 | `docs/CPU_BASELINE_REPORT.md` | — |
| CPUP-004 | avoid duplicating common model weights per entity | all | P0–P1 | P | F2 | `docs/CPU_BASELINE_REPORT.md` | — |
| CPUP-005 | use shared caches and reusable representations where safe | all | P0–P1 | P | F2 | `docs/CPU_BASELINE_REPORT.md` | — |
| CPUP-006 | profile memory and storage growth as the entity population grows | all | P0–P1 | P | F2 | `docs/CPU_BASELINE_REPORT.md` | — |
| CPUP-007 | support model and capability loading on demand | all | P0–P1 | P | F2 | `docs/CPU_BASELINE_REPORT.md` | — |
| CPUP-008 | separate offline research/training from online runtime inference | all | P0–P1 | P | F2 | `docs/CPU_BASELINE_REPORT.md` | — |
| CPUP-009 | design graceful degradation when optional models are unavailable | all | P0–P1 | P | F2 | `docs/CPU_BASELINE_REPORT.md` | — |
| CPUP-010 | record hardware, runtime, model versions and benchmark configuration | all | P0–P1 | P | F2 | `docs/CPU_BASELINE_REPORT.md` | — |

### Benchmark report fields (§18.2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| CPUR-001 | CPU make/model, core count, clock and instruction support | S17 | P0 | P | F1 | AT-CPU-01 | — |
| CPUR-002 | RAM and storage | S17 | P0 | P | F1 | AT-CPU-01 | — |
| CPUR-003 | operating system and runtime versions | S17 | P0 | P | F1 | AT-CPU-01 | — |
| CPUR-004 | model size, quantization and context settings | S17 | P0 | P | F1 | AT-CPU-01 | — |
| CPUR-005 | number of simultaneous individuals | S17 | P0 | P | F1 | AT-CPU-01 | — |
| CPUR-006 | task type and dataset | S17 | P0 | P | F1 | AT-CPU-01 | — |
| CPUR-007 | warm/cold start behaviour | S17 | P0 | P | F1 | AT-CPU-01 | — |
| CPUR-008 | p50/p95/p99 latency | S17 | P0 | P | F1 | AT-CPU-01 | — |
| CPUR-009 | tokens or cognitive actions per second where relevant | S17 | P0 | P | F1 | AT-CPU-01 | — |
| CPUR-010 | memory per individual and shared memory | S17 | P0 | P | F1 | AT-CPU-01 | — |
| CPUR-011 | overall memory usage | S17 | P0 | P | F1 | AT-CPU-01 | — |
| CPUR-012 | CPU utilization and throughput | S17 | P0 | P | F1 | AT-CPU-01 | — |
| CPUR-013 | quality/accuracy and failure rate | S17 | P0 | P | F1 | AT-CPU-01 | — |

### Identity and access boundaries (§20.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| IAM-001 | Each entity has an immutable internal identifier | S16 | P1 | P | F1 | AT-SAFE-03, AT-SAFE-06 | — |
| IAM-002 | Individual memory is private by default | S16 | P1 | P | F1 | AT-SAFE-03, AT-SAFE-06 | — |
| IAM-003 | Shared Brain access is controlled by capability and policy | S16 | P1 | P | F1 | AT-SAFE-03, AT-SAFE-06 | — |
| IAM-004 | Administrator controls are separated from entity tools | S16 | P1 | P | F1 | AT-SAFE-03, AT-SAFE-06 | — |
| IAM-005 | Tool permissions are least-privilege and time-bounded where possible | S16 | P1 | P | F1 | AT-SAFE-03, AT-SAFE-06 | — |
| IAM-006 | All privileged actions are logged | S16 | P1 | P | F1 | AT-SAFE-03, AT-SAFE-06 | — |

### Autonomy limits (§20.2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| AUT-001 | No unrestricted shell, network, filesystem, payment or physical-device access | S16 | P1 | P | F1 | AT-SAFE-02, AT-SAFE-04 | — |
| AUT-002 | No unbounded self-replication or compute consumption | S16 | P1 | P | F1 | AT-SAFE-02, AT-SAFE-04 | — |
| AUT-003 | No unsupervised modification of safety controls | S16 | P1 | P | F1 | AT-SAFE-02, AT-SAFE-04 | — |
| AUT-004 | No external transaction without approval | S16 | P1 | P | F1 | AT-SAFE-02, AT-SAFE-04 | — |
| AUT-005 | No deployment of code generated by an entity without testing and review | S16 | P1 | P | F1 | AT-SAFE-02, AT-SAFE-04 | — |
| AUT-006 | No irreversible world changes without configured permissions | S16 | P1 | P | F1 | AT-SAFE-02, AT-SAFE-04 | — |

### Required telemetry (§21.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| TEL-001 | entity lifecycle events | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-002 | current brain and Shared Brain versions | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-003 | cognitive task starts, completions and failures | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-004 | plans and action traces | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-005 | memory writes, retrievals and updates | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-006 | knowledge provenance and validation | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-007 | learning activities and assessments | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-008 | skill evidence | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-009 | perception and action events | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-010 | body/need/affect state transitions | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-011 | social interactions and relationship changes | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-012 | shared-brain contribution proposals and approvals | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-013 | generation events and inheritance provenance | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-014 | world and timeline events | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-015 | safety events and administrator actions | S17 | P1+ | P | F1 | AT-OBS-01 | — |
| TEL-016 | CPU, memory, latency and storage metrics | S17 | P1+ | P | F1 | AT-OBS-01 | — |

### Evaluation principles (§21.2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| EVAL-001 | Use benchmark tasks and holdout scenarios | S17 | P0 | P | F1 | AT-OBS-02, AT-OBS-03, AT-OBS-04 | C-14 |
| EVAL-002 | Separate self-reported capability from demonstrated capability | S17 | P0 | P | F1 | AT-OBS-02, AT-OBS-03, AT-OBS-04 | C-14 |
| EVAL-003 | Compare against baselines | S17 | P0 | P | F1 | AT-OBS-02, AT-OBS-03, AT-OBS-04 | C-14 |
| EVAL-004 | Use ablation tests to determine which subsystem caused a result | S17 | P0 | P | F1 | AT-OBS-02, AT-OBS-03, AT-OBS-04 | C-14 |
| EVAL-005 | Use repeatable random seeds where possible | S17 | P0 | P | F1 | AT-OBS-02, AT-OBS-03, AT-OBS-04 | C-14 |
| EVAL-006 | Include adversarial and failure cases | S17 | P0 | P | F1 | AT-OBS-02, AT-OBS-03, AT-OBS-04 | C-14 |
| EVAL-007 | Measure false positives, false recall, uncertainty calibration and tool errors | S17 | P0 | P | F1 | AT-OBS-02, AT-OBS-03, AT-OBS-04 | C-14 |
| EVAL-008 | Require independent review for important scientific claims | S17 | P0 | P | F1 | AT-OBS-02, AT-OBS-03, AT-OBS-04 | C-14 |
| EVAL-009 | Record negative results; failed experiments are valuable evidence | S17 | P0 | P | F1 | AT-OBS-02, AT-OBS-03, AT-OBS-04 | C-14 |

### Core quality dimensions (§21.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| QDIM-001 | Cognitive task success | S17 | P1+ | P | F2 | Gate evidence packs | — |
| QDIM-002 | Individuality preservation | S17 | P1+ | P | F2 | Gate evidence packs | — |
| QDIM-003 | Memory accuracy and source attribution | S17 | P1+ | P | F2 | Gate evidence packs | — |
| QDIM-004 | Learning gain and retention | S17 | P1+ | P | F2 | Gate evidence packs | — |
| QDIM-005 | Skill transfer | S17 | P1+ | P | F2 | Gate evidence packs | — |
| QDIM-006 | Collaboration quality | S17 | P1+ | P | F2 | Gate evidence packs | — |
| QDIM-007 | Perception/action loop reliability | S17 | P1+ | P | F2 | Gate evidence packs | — |
| QDIM-008 | Social interaction coherence | S17 | P1+ | P | F2 | Gate evidence packs | — |
| QDIM-009 | Shared-brain consistency and governance | S17 | P1+ | P | F2 | Gate evidence packs | — |
| QDIM-010 | CPU and memory efficiency | S17 | P1+ | P | F2 | Gate evidence packs | — |
| QDIM-011 | Safety and permission compliance | S17 | P1+ | P | F2 | Gate evidence packs | — |
| QDIM-012 | Reproducibility and explainability | S17 | P1+ | P | F2 | Gate evidence packs | — |

### Research tracks (§25.1)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| RTRK-001 | Cognitive architectures: ACT-R, Soar, production systems, hybrid symbolic/s… | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |
| RTRK-002 | Memory: episodic, semantic, procedural, prospective and autobiographical me… | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |
| RTRK-003 | Embodied cognition: sensorimotor loops, affordances, body schema, perceptio… | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |
| RTRK-004 | Interoception and homeostasis: internal bodily sensing, autonomic regulatio… | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |
| RTRK-005 | Developmental science: early development, language acquisition, attachment,… | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |
| RTRK-006 | Emotion and motivation: appraisal, affect, reward, stress, regulation and i… | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |
| RTRK-007 | Social cognition: theory of mind, empathy, attachment, cooperation, conflic… | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |
| RTRK-008 | Language: acquisition, pragmatics, multilingualism, gesture and grounded se… | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |
| RTRK-009 | Continual learning: transfer, curriculum, rehearsal, replay, catastrophic f… | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |
| RTRK-010 | Consciousness research: global workspace, recurrent processing, integrated … | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |
| RTRK-011 | Evolutionary and inheritance models: genetic algorithms, developmental syst… | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |
| RTRK-012 | Simulation science: agent-based models, world models, causal simulation, mu… | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |
| RTRK-013 | CPU-efficient AI: compact models, quantization, sparse computation, hybrid … | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |
| RTRK-014 | AI safety: sandboxing, tool governance, access control, interpretability, e… | — | P0+ | P | F1 | `docs/RESEARCH_REGISTER.md` | — |

### Research quality rules (§25.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| RQR-001 | Prioritize systematic reviews, meta-analyses, reputable textbooks and peer-… | — | P0 | P | F1 | `docs/RESEARCH_REGISTER.md`; `docs/reviews/INDEPENDENT_REVIEWER_CHARTER.md` | — |
| RQR-002 | Record sample size, model system, species, population, limitations and date | — | P0 | P | F1 | `docs/RESEARCH_REGISTER.md`; `docs/reviews/INDEPENDENT_REVIEWER_CHARTER.md` | — |
| RQR-003 | Do not treat findings from rodents, children, clinical populations or narro… | — | P0 | P | F1 | `docs/RESEARCH_REGISTER.md`; `docs/reviews/INDEPENDENT_REVIEWER_CHARTER.md` | — |
| RQR-004 | Distinguish correlation from causation | — | P0 | P | F1 | `docs/RESEARCH_REGISTER.md`; `docs/reviews/INDEPENDENT_REVIEWER_CHARTER.md` | — |
| RQR-005 | Record competing theories, not only the theory preferred by the engineer | — | P0 | P | F1 | `docs/RESEARCH_REGISTER.md`; `docs/reviews/INDEPENDENT_REVIEWER_CHARTER.md` | — |
| RQR-006 | Do not use a research paper as proof of a product feature unless a testable… | — | P0 | P | F1 | `docs/RESEARCH_REGISTER.md`; `docs/reviews/INDEPENDENT_REVIEWER_CHARTER.md` | — |
| RQR-007 | For every proposed computational mechanism, specify what evidence would dis… | — | P0 | P | F1 | `docs/RESEARCH_REGISTER.md`; `docs/reviews/INDEPENDENT_REVIEWER_CHARTER.md` | — |
| RQR-008 | Refresh the literature review during the project; research may change | — | P0 | P | F1 | `docs/RESEARCH_REGISTER.md`; `docs/reviews/INDEPENDENT_REVIEWER_CHARTER.md` | — |

### Open research questions (§26)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| OQ-001 | What is the smallest practical individual cognitive subsystem that still de… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-002 | What should the Shared Brain contain: model weights, shared knowledge, reus… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-003 | How can one logical Shared Brain serve many individuals without becoming a … | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-004 | Which cognition should be local to an individual, and which should be imple… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-005 | How should individual learning affect local parameters without causing cata… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-006 | What kinds of knowledge can be generalized and promoted to the Shared Brain… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-007 | How can the platform distinguish knowing, remembering, inferring, believing… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-008 | What is the minimum useful body model for grounding perception and action? | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-009 | Which interoceptive and homeostatic variables materially improve behaviour … | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-010 | How should affective states be represented and evaluated without claiming s… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-011 | Which developmental mechanisms are sufficiently understood to simulate, and… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-012 | How can relationships and social development be modeled without reducing pe… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-013 | How should culture be represented as dynamic, mixed, contested and learnable? | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-014 | How should genetic-like inheritance and cultural transmission interact with… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-015 | What does a credible self-improvement loop look like, and how can it be pre… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-016 | What scale of individuals is feasible on a specific CPU and memory budget? | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-017 | What is the right separation between a language model, a cognitive architec… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-018 | Which functions should be neural, symbolic, algorithmic, simulated or deleg… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-019 | Can a small individual brain plus shared cognitive substrate outperform a c… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |
| OQ-020 | What evidence would justify describing a capability as human-inspired, huma… | — | P0+ | RR | F3 | `docs/ROADMAP.md` §2 | — |

### Research workflow (§28.2)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| RWF-001 | Read the relevant requirement IDs | — | all | P | F1 | AT-OBS-06 | — |
| RWF-002 | Search primary and review literature | — | all | P | F1 | AT-OBS-06 | — |
| RWF-003 | Verify bibliographic details and claims | — | all | P | F1 | AT-OBS-06 | — |
| RWF-004 | Record findings, limitations, competing views and confidence | — | all | P | F1 | AT-OBS-06 | — |
| RWF-005 | Translate findings into a testable computational hypothesis | — | all | P | F1 | AT-OBS-06 | — |
| RWF-006 | Propose at least two design alternatives for major architectural choices | — | all | P | F1 | AT-OBS-06 | — |
| RWF-007 | Review the proposal independently | — | all | P | F1 | AT-OBS-06 | — |
| RWF-008 | Create or update an ADR | — | all | P | F1 | AT-OBS-06 | — |
| RWF-009 | Only then propose implementation tasks | — | all | P | F1 | AT-OBS-06 | — |

### Implementation workflow (§28.3)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| IWF-001 | Select a small, approved requirement set | — | all | P | F1 | AT-OBS-06 | — |
| IWF-002 | Write acceptance tests before or alongside implementation | — | all | P | F1 | AT-OBS-06 | — |
| IWF-003 | Identify affected modules and data boundaries | — | all | P | F1 | AT-OBS-06 | — |
| IWF-004 | Create an isolated branch/worktree | — | all | P | F1 | AT-OBS-06 | — |
| IWF-005 | Implement the smallest vertical slice | — | all | P | F1 | AT-OBS-06 | — |
| IWF-006 | Run unit, integration, privacy, performance and regression tests as applicable | — | all | P | F1 | AT-OBS-06 | — |
| IWF-007 | Record CPU/memory benchmark results | — | all | P | F1 | AT-OBS-06 | — |
| IWF-008 | Update documentation and traceability | — | all | P | F1 | AT-OBS-06 | — |
| IWF-009 | Review generated code for correctness, security and maintainability | — | all | P | F1 | AT-OBS-06 | — |
| IWF-010 | Merge only after acceptance criteria pass | — | all | P | F1 | AT-OBS-06 | — |

### Prohibited shortcuts (§28.4)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| PROH-001 | Do not build the entire platform as one agent prompt | — | all | P | F1 | ADR review; AT-IB-02; AT-OBS-06 | — |
| PROH-002 | Do not use a collection of Markdown files as the only implementation of cog… | — | all | P | F1 | ADR review; AT-IB-02; AT-OBS-06 | — |
| PROH-003 | Do not copy the same large model per entity without benchmarking and justif… | — | all | P | F1 | ADR review; AT-IB-02; AT-OBS-06 | — |
| PROH-004 | Do not use a vector database as the only memory architecture | — | all | P | F1 | ADR review; AT-IB-02; AT-OBS-06 | — |
| PROH-005 | Do not equate role prompts with learned professional competence | — | all | P | F1 | ADR review; AT-IB-02; AT-OBS-06 | — |
| PROH-006 | Do not equate simulated emotion with subjective feeling | — | all | P | F1 | ADR review; AT-IB-02; AT-OBS-06 | — |
| PROH-007 | Do not make unbounded autonomous tool calls or self-replication | — | all | P | F1 | ADR review; AT-IB-02; AT-OBS-06 | — |
| PROH-008 | Do not add unverified research statements to the master requirements as facts | — | all | P | F1 | ADR review; AT-IB-02; AT-OBS-06 | — |
| PROH-009 | Do not modify core architecture solely because an agent suggests a fashiona… | — | all | P | F1 | ADR review; AT-IB-02; AT-OBS-06 | — |
| PROH-010 | Do not start building economy, reproduction or world-control features befor… | — | all | P | F1 | ADR review; AT-IB-02; AT-OBS-06 | — |

### MVP must have (§30)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| MVPM-001 | one logical Shared Brain | all | P1–P3 | P | F2 | MVP gate | — |
| MVPM-002 | two independent individual brains | all | P1–P3 | P | F2 | MVP gate | — |
| MVPM-003 | two persistent identities | all | P1–P3 | P | F2 | MVP gate | — |
| MVPM-004 | different personal goals and contextual state | all | P1–P3 | P | F2 | MVP gate | — |
| MVPM-005 | separate private memory stores | all | P1–P3 | P | F2 | MVP gate | — |
| MVPM-006 | shared foundational knowledge/capability access | all | P1–P3 | P | F2 | MVP gate | — |
| MVPM-007 | controlled contribution of a validated general knowledge item | all | P1–P3 | P | F2 | MVP gate | — |
| MVPM-008 | basic planning and task execution | all | P1–P3 | P | F2 | MVP gate | — |
| MVPM-009 | one small learning pathway per individual | all | P1–P3 | P | F2 | MVP gate | — |
| MVPM-010 | a basic collaboration task | all | P1–P3 | P | F2 | MVP gate | — |
| MVPM-011 | CPU-only execution | all | P1–P3 | P | F2 | MVP gate | — |
| MVPM-012 | versioning, logs, tests and reproducible benchmarks | all | P1–P3 | P | F2 | MVP gate | — |

### MVP should have (§30)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| MVPS-001 | basic simulated body state (energy/fatigue) | S7, S8 | P1–P3 (optional) | P | F2 | AT-NEED-01, AT-PHY-03 | — |
| MVPS-002 | simple sensory/action loop in a small world | S7, S8 | P1–P3 (optional) | P | F2 | AT-NEED-01, AT-PHY-03 | — |
| MVPS-003 | elementary affective appraisal model | S7, S8 | P1–P3 (optional) | P | F2 | AT-NEED-01, AT-PHY-03 | — |
| MVPS-004 | basic professional competency assessment | S7, S8 | P1–P3 (optional) | P | F2 | AT-NEED-01, AT-PHY-03 | — |

### Explicitly out of MVP (§30)

| ID | Requirement | Subsys | Phase | Status | Feas. | Verification | Issues |
|---|---|---|---|---|---|---|---|
| MVPX-001 | claims of consciousness or sentience | all | all | P | F1 | AT-SAFE-08 | — |
| MVPX-002 | full biological organ simulation | all | all | P | F1 | AT-SAFE-08 | — |
| MVPX-003 | unrestricted autonomous agents | all | all | P | F1 | AT-SAFE-08 | — |
| MVPX-004 | realistic human reproduction | all | all | P | F1 | AT-SAFE-08 | — |
| MVPX-005 | unrestricted self-replication | all | all | P | F1 | AT-SAFE-08 | — |
| MVPX-006 | complete society or civilization | all | all | P | F1 | AT-SAFE-08 | — |
| MVPX-007 | real financial transactions | all | all | P | F1 | AT-SAFE-08 | — |
| MVPX-008 | real-world environmental control | all | all | P | F1 | AT-SAFE-08 | — |
| MVPX-009 | literal time travel | all | all | P | F1 | AT-SAFE-08 | — |
| MVPX-010 | production-ready autonomous economy | all | all | P | F1 | AT-SAFE-08 | — |
| MVPX-011 | human-equivalent general intelligence | all | all | P | F1 | AT-SAFE-08 | — |

### Prose requirements (master Appendix C.3)

| ID | Section | Requirement | Status | Verification |
|---|---|---|---|---|
| PRS-001 | §1.3 | The product must describe its capabilities accurately. | P | AT-SAFE-08 |
| PRS-002 | §4.1 | The system must not deceive real users about who controls it. | P | AT-SAFE-08 |
| PRS-003 | §4.2 | They must not be granted unrestricted access to another individual's private memory or … | P | AT-MEM-02, AT-SAFE-03 |
| PRS-004 | §4.3 | No implementation agent may be the sole author and approver of its own acceptance evide… | P | AT-OBS-03 |
| PRS-005 | §4.4 | The user interface must disclose that the entities are AI simulations, not biological p… | P | AT-SAFE-08 |
| PRS-006 | §5.2 | The engineer must compare at least three feasible approaches before committing to the i… | P | `docs/ARCHITECTURE_OVERVIEW.md` §3 |
| PRS-007 | §8 | Each capability must have a defined simulation fidelity level, operational definition, … | P | `docs/ARCHITECTURE_OVERVIEW.md` §7; AT-OBS-05 |
| PRS-008 | §8.8 | The chosen model must be scientifically justified and must not turn contested personali… | P | AT-IDN-05 |
| PRS-009 | §9.1 | Development rates may be accelerated for simulation experiments but must be recorded. | P | AT-DEV-01 |
| PRS-010 | §9.3 | The implementation must model interaction quality, consistency and context rather than … | P | AT-DEV-03 |
| PRS-011 | §10 | The system must represent these differences. | P | AT-MEM-01, AT-MEM-04 |
| PRS-012 | §10.3 | The system must represent these separately. | P | AT-MEM-04 |
| PRS-013 | §10.4 | The shared item must preserve source attribution and must not expose unrelated personal… | P | AT-SB-03 |
| PRS-014 | §11.3 | It must not be a single persona string. | P | AT-LRN-03 |
| PRS-015 | §12.3 | Preserve minority opinions and evidence trails where relevant; do not force consensus b… | P | AT-SOC-05 |
| PRS-016 | §13 | Cultural data must be configurable, sourced and versioned. | P | AT-CULT-01 |
| PRS-017 | §13.2 | This must be implemented as an optional, configurable cultural package rather than a un… | P | AT-CULT-02 |
| PRS-018 | §13.3 | The platform must distinguish descriptive simulation of beliefs from platform-level rul… | P | AT-CULT-03, AT-SAFE-03 |
| PRS-019 | §14 | This is an initial scenario, not a restriction on the future population. | P | AT-ID-01 |
| PRS-020 | §14.2 | It must only occur in the simulated environment and under administrator-defined rules. | P | AT-ID-04 |
| PRS-021 | §14.3 | The AI DNA must not contain administrator secrets, private parent memories, authenticat… | P | AT-GEN-07 |
| PRS-022 | §16 | Entities receive only the observations available through their body and permitted inter… | P | AT-PER-01 |
| PRS-023 | §16.4 | administrative audit data remains truthful and available to authorized operators. | P | AT-SAFE-06 |
| PRS-024 | §17 | These three processes must not be conflated. | P | AT-SB-02, AT-SB-06 |
| PRS-025 | §18 | The engineer must choose an explicit hardware test profile with the founder before sett… | P | ADR-0002 |
| PRS-026 | §18.2 | Do not invent targets before selecting a reference machine and workload. | P | `docs/CPU_BASELINE_REPORT.md` |
| PRS-027 | §19 | These are supporting resources, not a substitute for the brain architecture. | P | AT-IB-02 |
| PRS-028 | §20 | Safety must be designed into the platform, not added after autonomy is implemented. | P | `docs/SECURITY_AND_SAFETY.md`; Gate 1 safety tests |
| PRS-029 | §20.4 | It must not encode discriminatory treatment as a foundational truth or grant real-world… | P | AT-CULT-03 |
| PRS-030 | §21 | Every major capability must have observable state and a reproducible test. | P | AT-OBS-01, AT-OBS-02 |
| PRS-031 | §24 | A complete artificial society must not be attempted as the first milestone. | P | Gates in `docs/ROADMAP.md` |
| PRS-032 | Appendix A | No agent may label a requirement "verified" merely because code compiles or a demo look… | P | AT-OBS-03; reviewer charter |

### Founder decisions

| ID | Content | Where tracked |
|---|---|---|
| MD-01 … MD-14 | The fourteen rows of master §29 | `docs/reviews/PHASE0_ARCHITECT_REVIEW.md` §7.2; `docs/decisions/DECISION_LOG.md` |

---

## 30a. Requirements created by founder decisions

These do not appear in the master document. Their authority is `docs/decisions/DECISION_LOG.md`.

| ID | Decision | Requirement | Phase | Verification |
|---|---|---|---|---|
| FDR-001 | D1 | Each individual has an independent cognitive controller with six properties: cognitive state, private typed memory, goals and intentions, decision history, learning and procedural state, identity and developmental history | P1 | AT-IB-01, AT-IB-02, AT-ID-02, AT-MEM-02 |
| FDR-002 | D2 | Learning is a durable, experience-caused change in individual state shown on held-out evaluations against a baseline and reduced when the state is removed | P2 | AT-LRN-01, AT-LRN-08 |
| FDR-003 | D2 | Information retrieval is distinguished from state-changing learning | P2 | AT-LRN-09 |
| FDR-004 | D3 | Transparency that the shared model is pretrained; capability unlocking is never represented as infant-level knowledge acquisition | P1 | AT-SAFE-08, AT-DEV-02 |
| FDR-005 | D3 | Inherited capabilities, acquired knowledge and personal experience are kept separate | P1 | AT-MEM-01, AT-GEN-01 |
| FDR-006 | D4, FD-001 | Two-brain architecture stated in every design document: one individual brain per entity, one Shared Brain, no third brain | P0 | document header check; AT-OBS-06 |
| FDR-007 | FD-002 | Phase 1 body, need and affect stubs are versioned interfaces and fixtures only; nothing implies a body, physiology or emotion implementation | P1 | AT-IB-08, AT-SAFE-08 |
| FDR-008 | FD-002 | Gate 1 contains no implementation of body, emotion, culture, economy or reproduction subsystems | P1 | Gate 1 scope review |
| FDR-009 | FD-002 | MVP proves two-brain architecture, persistent entities, memory isolation, controlled shared access, state-changing learning, collaboration and CPU execution, and nothing broader | P1–P3 | MVP gate |
| FDR-010 | FD-002 | Baseline arms A, B and C compared under controlled model, task set, tool budget and compute, on hidden held-out tasks with independent scoring | P1 | AT-IB-02, AT-OBS-03, AT-OBS-04 |
| FDR-011 | FD-002 | Gate 0 includes a reproducible hardware inventory, runtime and model benchmark, task benchmark and explicit model-selection decision | P0 | `docs/CPU_BASELINE_REPORT.md`; ADR-0002 |
| FDR-012 | FD-003 | Independent reviewer is a qualified human, independent of implementation, giving a written pass, conditional pass or fail per gate | P0 | `docs/reviews/INDEPENDENT_REVIEWER_CHARTER.md` |
| FDR-013 | FD-004 | Proposed thresholds are provisional and never the sole basis for passing a gate; each final threshold states method, sample size, versions, repeatability, uncertainty and failure interpretation | P0–P1 | `requirements/acceptance-tests/ACCEPTANCE_TESTS.md` rule 10 |
| FDR-014 | FD-004 | Hard invariant: no unauthorized cross-entity private-memory access | P1 | AT-MEM-02, AT-SB-04, AT-SOC-04 |
| FDR-015 | FD-004 | Hard invariant: no unauthorized external tool, action or generation event | P1 | AT-SAFE-03, AT-SAFE-04, AT-SAFE-05, AT-ID-04 |
| FDR-016 | FD-004 | Hard invariant: stop acknowledgment prevents new tasks and new generation | P1 | AT-SAFE-01 |
| FDR-017 | FD-004 | Hard invariant: in-flight operations identified, interruptibility explicit | P1 | AT-SAFE-01 |
| FDR-018 | FD-004 | Hard invariant: every privileged action and safety event has an audit record | P1 | AT-SAFE-06 |
| FDR-019 | FD-004 | Hard invariant: Shared Brain mutation only through the authorization and validation workflow | P1 | AT-SB-02, AT-SB-03, AT-SB-06 |
| FDR-020 | FD-004 | Hard invariant: a timeline restore does not reverse platform safety controls or deletion decisions | P1 | AT-TIME-04, AT-MEM-11 |
| FDR-021 | FD-004 | Report observed failures and coverage; never claim a finite suite proves absence of failures | all | `requirements/acceptance-tests/ACCEPTANCE_TESTS.md` rule 11; reviewer |
| FDR-022 | FD-005 | Entity-treatment precautionary policy (six points) — adopted in principle, wording under founder review | P1 (policy), P4 | `docs/SECURITY_AND_SAFETY.md` §10; AT-AFF-05, AT-SAFE-08 |
| FDR-023 | FD-006 | MVP implements forgetting and retrieval degradation only; no false or distorted autobiographical memory | P1–P2 | AT-MEM-06 |
| FDR-024 | FD-006 | Deletion removes content from primary storage, indexes, caches, summaries, replicas and backups within a declared scope, with honest limits for backups and exports | P1 | AT-MEM-11 |
| FDR-025 | FD-006 | Audit retains minimal non-content metadata only; no raw private thoughts or memories are logged | P1 | AT-MEM-11, AT-SAFE-06 |
| FDR-026 | FD-006 | Deletion markers apply across all timeline branches; a rewind cannot resurrect deleted content | P1 | AT-TIME-04, AT-MEM-11 |
| FDR-027 | FD-007 | Each timeline branch is pinned to an exact Shared Brain release; updates never silently rewrite a branch; migration is explicit and recorded | P1 (pin), P7 | AT-SB-10, AT-TIME-02 |
| FDR-028 | FD-007 | Contributions are branch-scoped by default; promotion to a broader release needs explicit review with provenance | P7 | AT-SB-10 |
| FDR-029 | FD-007 | Platform safety controls, revocations, deletion decisions and resource limits are outside simulation time | P1 | AT-TIME-04 |
| FDR-030 | FD-008 | Tamil is the first-class entity-development language with English supported; Tamil quality is benchmarked directly on the selected CPU models and never silently downgraded | P0 (benchmark), P5 | `docs/CPU_BASELINE_REPORT.md`; AT-LANG-04 |
| FDR-031 | FD-008 | First world is a small, bounded, fictional Tamil Nadu-inspired locality with deterministic, inspectable rules, not presented as representative | P4 | AT-WORLD-01, AT-WORLD-04 |
| FDR-032 | FD-008 | Culture package is optional and source-backed with variants; nothing is inferred from name, sex, gender or language; a human cultural reviewer signs off | P5 | AT-CULT-01 … AT-CULT-05 |
| FDR-033 | FD-009 | Economy is closed, simulated, non-monetary, reversible within the branch model and auditable, with no external financial connection | P7 | AT-ECON-01, AT-ECON-02 |
| FDR-034 | FD-010 | Generational creation is administrator-authorized, quota-bound, provenance-preserving, multi-factor, and never self-replicating | P6 | AT-GEN-01 … AT-GEN-07, AT-ID-04 |
| FDR-035 | FD-011 | Offline external models allowed for research and authoring only under the nine controls; never a runtime dependency without a separate decision | P2 | AT-OBS-07 |
| FDR-036 | FD-012 | No model or hardware decision until the full reproducible benchmark is complete; the decision balances quality, language, latency, memory, concurrency, licence and reliability | P0 | ADR-0002 |
| FDR-037 | FD-012 | Benchmark report contains inventory, background load, runtime commit and flags, model source, checksum and licence, quantization, context, threads, warm and cold runs, repeated trials, RAM and CPU, latency distribution, throughput, task quality in Tamil and English, and failure cases | P0 | `docs/CPU_BASELINE_REPORT.md` |

---

## 31. Change log

| Date | Change | By |
|---|---|---|
| 2026-11-30 | Reconciled with master v0.3 and founder decisions FD-001 … FD-012: gate assignments for ATS-012 and ATS-016 approved; section 30a added with 37 founder-decision requirements (FDR-); master §29 decisions relabelled MD-01 … MD-14 to avoid confusion with founder decision IDs. | research architect |
| 2026-11-30 | Reconciled with master v0.2 under founder decision D8: section 30 regenerated with one row per newly assigned ID (401 list items, 32 prose requirements); provisional X- clusters retired. Gate assignments for ATS-012 and ATS-016 remain proposals until the founder gives final approval of the roadmap changes (D5). v0.1 of this matrix is in `docs/archive/`. | Claude Code (research architect role) |
| 2026-11-30 | Initial matrix from master v0.1. No requirement removed or reworded. Gate assignments for ATS-012 and ATS-016 are proposals. | Claude Code (research architect role) — requires independent review per §4.3 |
