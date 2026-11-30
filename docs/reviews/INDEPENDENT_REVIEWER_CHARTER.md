# Independent Reviewer — Requirements and Responsibilities

**Document ID:** AHAP-REV-001 · **Version:** 0.1 · **Date:** 2026-11-30
**Status:** Prepared at the founder's request (D7) and aligned with the founder's criteria of 2026-11-30 (FD-003). **No reviewer is appointed; the founder is to nominate one.**
**Architecture (founder decision D4):** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Basis:** master §4.3 ("No implementation agent may be the sole author and approver of its own acceptance evidence"), §21.2 ("Require independent review for important scientific claims"), Gate 0 ("independently reviewed"), R-011, R-012.

---

## 1. Purpose

To give the founder a judgement on the research, architecture and evidence that does not come from whoever produced them.

## 2. Independence requirements

The reviewer, or the review panel taken together:

1. did not write the documents or code under review and does not report to whoever did;
2. is not the implementation agent and has no stake in a gate passing;
3. is **not solely an AI system**. Claude, Codex or any implementation agent may assist a review — for example by re-checking citations or re-running tests — but a named human is accountable for every finding and signs the report (D7);
4. if an AI system assists, it is a different system or a fresh session from the one that produced the work, and its outputs are treated as leads to verify, not findings;
5. declares any conflict of interest in writing before starting.

## 3. Qualification criteria (FD-003)

The reviewer is a **human** with demonstrated experience in at least two of:

- machine learning systems and local inference;
- cognitive architectures or computational cognitive science;
- experimental design, benchmarking and reproducibility;
- memory, continual learning or multi-agent systems;
- software architecture and safety-critical engineering.

The reviewer must:

1. be independent of the implementation team and not approve their own work;
2. inspect source evidence, experiments, benchmark scripts and raw results;
3. challenge assumptions and request replication;
4. review the two-brain boundary and the individuality tests;
5. report limitations, conflicts of interest and unresolved risks;
6. provide a written finding for each gate: **pass**, **conditional pass** or **fail**.

**Specialist reviewers.** Additional human specialists may be required for cultural heritage (required for ATS-012 at Gate 5), medical or biological matters, legal matters or other domains. A single general reviewer is not presented as expert in every discipline.

## 4. Responsibilities

### 4.1 At Gate 0 — the Phase 0 documents

1. **Citations.** Take a sample of at least 30 sources from `docs/RESEARCH_REGISTER.md`, weighted toward those an ADR relies on and those checked at metadata level only. For each, confirm that it exists, that the details match, and that it supports the claim made. Report the error rate.
2. **Claims.** For each row of `docs/reviews/PHASE0_ARCHITECT_REVIEW.md` §2, judge whether the verdict follows from the evidence; name counter-evidence that was missed.
3. **Architecture.** Challenge ADR-0001 and ADR-0005: are the options complete, are the disconfirmation conditions real, is the recommendation the architect's preference dressed as evidence?
4. **Tests.** For the Gate 1 tests in `requirements/acceptance-tests/ACCEPTANCE_TESTS.md`, judge whether each could pass while the requirement is in fact unmet, and whether each threshold is defensible.
5. **Benchmark.** Re-run a subset of `benchmarks/cpu_baseline.py` and compare with `docs/CPU_BASELINE_REPORT.md`.
6. **Traceability.** Spot-check 30 requirements end to end: master text → matrix row → test.
7. **Omissions.** State what the review should have covered and did not.

### 4.2 At every later gate

1. Confirm the evidence pack is complete: comparison arms, at least one ablation, failures as well as passes, versions and seeds.
2. Confirm tests were pre-registered before the run and not changed after it.
3. Re-run a sample of tests from the recorded configuration.
4. Confirm that graders are deterministic checkers or independent judges with measured human agreement.
5. Confirm that no requirement is marked Verified without test evidence (master Appendix A).
6. Check claims in user-facing text against the term registry and the disclosure rules.

### 4.3 Standing

- May request any artifact, log or configuration.
- May require a test to be re-run or added.
- Reports directly to the founder.

## 5. What the reviewer does not do

- Does not implement, fix or redesign what is under review.
- Does not approve a gate. The reviewer recommends; the founder decides.

## 6. Deliverable

A written report per gate containing: scope and method; what was sampled and how; findings graded **Blocking**, **Major** or **Minor**, each with evidence; a finding of **pass**, **conditional pass** or **fail**; and a list of what was not reviewed. The architect responds in writing to each finding; both documents are kept with the gate record.

## 7. Rules for disagreement

A Blocking finding stops the gate until the founder rules. Disagreements are recorded, with both positions, in the decision log; they are not resolved by editing the finding.

## 8. What the founder needs to decide

1. Who: one person or a panel; named.
2. Whether AI assistance to the reviewer is permitted, and which system.
3. How much time per gate is expected.
4. Whether the Gate 0 review covers everything in §4.1 or a reduced first pass.

## 9. Known issues the Gate 0 reviewer should start with

These are the places the architect considers the work weakest:

1. Most sources were verified from abstracts or metadata, not full texts.
2. Several findings on homogenization and small-model limits rest on 2026 preprints.
3. The recommended architecture is the one its author finds most tractable.
4. The benchmark's cognitive task set is small (40 items) and was written by the same author as the architecture.
5. Creativity, economics and world simulation were not researched.
6. The ACT-R project site could not be reached to verify one master reference.
