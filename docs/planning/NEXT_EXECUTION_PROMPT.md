# Next Execution Prompt

**Prepared:** 2026-11-30, revised in the Phase 0 correction pass · **Contains exactly one proposed research assignment.**

## Status: PROPOSED — NOT AUTHORIZED — NOT EXECUTED

Founder authorization is required before RA-0001 begins. Nothing in it has been done. No employee has been assigned or contacted.

State when this was written: no research assignment has been authorized. The CPU benchmark's main pass has raw result files for four candidate models in `benchmarks/results/`. Its supplementary pass (Tamil tasks, repeated trials, failure logging) was still running and had produced a result file for one model. No model, runtime or reference machine has been selected, and ADR-0002 does not exist.

---

## Proposed research assignment RA-0001 — CPU baseline evidence analysis

### Research objective

Produce an auditable analysis of the existing CPU benchmark results for the four candidate models, documenting what has actually been measured on the project's available hardware, what the raw results support, what remains unmeasured, and what additional evidence would be required before making model, runtime or hardware decisions.

### Research question

What do the existing raw benchmark results establish about the performance, resource consumption, reliability and measured task quality of the four candidate models on the project's recorded CPU environment, and what important questions remain unanswered?

The assignment does **not** ask, and must not claim to answer, whether the two-brain architecture is viable.

### Kind of knowledge sought

Experimental observation: the project's own existing measurements. No literature search and no new measurement is part of this assignment.

### Evidence that may be used — and nothing else

- Raw benchmark result files under `benchmarks/results/`.
- The existing model manifest, `benchmarks/results/models_manifest.json`.
- `benchmarks/cpu_baseline.py`.
- `docs/CPU_BENCHMARK_PLAN.md`.
- Founder decision D6 and founder decision FD-012 in `docs/decisions/DECISION_LOG.md`.

No substitute measurements are created. No missing result is inferred. No missing configuration detail is silently reconstructed.

### Deliverable: `docs/CPU_BASELINE_REPORT.md`

Reporting each item below **where the raw evidence actually exists**:

1. Hardware and operating-system inventory.
2. Background system load.
3. Runtime version, commit and build flags.
4. Model source, checksum and licence.
5. Model quantization.
6. Context length.
7. Thread configuration.
8. Warm and cold run results.
9. Repeated trial results.
10. RAM and CPU usage.
11. Latency distribution.
12. Throughput.
13. Time to first token.
14. Concurrent-request performance.
15. Existing English task-quality results.
16. Existing Tamil task-quality results.
17. Failure cases.
18. Missing measurements.
19. Methodological limitations.
20. What conclusions are and are not supported.

For every item the evidence does not cover, the report uses one of these designations and nothing else: `NOT RECORDED` · `NOT MEASURED` · `RAW RESULT MISSING` · `NOT VERIFIED` · `HUMAN REVIEW PENDING`. No number is fabricated, estimated or filled in from general knowledge.

Other deliverables: the assignment folder `research/assignments/RA-0001/` with the assignment, every consultation and the collaboration record.

### Benchmark performance is not architecture viability

The report keeps two things apart:

- **What the benchmark data directly establishes** — measured speed, memory, concurrency behaviour, failures and task scores of single models on one machine.
- **What would need separate architectural or experimental validation.** The benchmarks do **not** establish, and the report must not say they establish:
  - private-memory isolation between individuals;
  - Shared Brain behaviour across individuals;
  - correct identity preservation;
  - two-person concurrent deliberation;
  - long-term development;
  - generational inheritance;
  - collaboration between individual entities;
  - the viability of the complete Artificial Human AI system.

### Model comparison, not model selection

RA-0001 may compare the four existing candidates on measured task quality, English and Tamil evidence, latency, memory, concurrency, licence and reliability. Tokens per second alone never determines a comparison. **RA-0001 does not select or approve a Shared Brain model, a runtime or reference hardware, and does not draft or approve an ADR.**

### Tamil

Tamil results stay explicitly unreviewed — `HUMAN REVIEW PENDING` — until a fluent human reviewer has evaluated the test items and the writing samples. Model-generated Tamil scores are not described as independently validated linguistic quality.

### Proposed roles

Proposed only. No employee is assigned or contacted by this document.

| Role | Employee |
|---|---|
| Lead author | R088 Computer Science Researcher — Local Inference and Learning Systems |
| Task-quality analysis and failure cases | R092 Evaluation and Benchmarking Researcher |
| Systems and performance consultation, if needed | R100 Systems and Performance Engineering Researcher |
| Statistical review, if needed | R007 Research Statistician |
| Tamil linguistic review preparation, if needed | R044 Tamil Linguistics Researcher |
| Data governance and licensing consultation, if needed | R099 Data Governance and Licensing Researcher |
| Source verification | R003 Source Verifier |
| Methodology audit | R004 Methodology Auditor |
| Independent reproducibility review | R008 Reproducibility Auditor |

Separate requirements that no employee can fill: the **independent human reviewer**, and a **fluent Tamil human reviewer**. Neither is appointed.

### Acceptance criteria

- Every number in the report is traceable to a raw result file, and the source verifier confirms it.
- Every gap carries one of the five designations above.
- Nothing is estimated, extrapolated to other hardware, or presented as measured when it was not.
- Failures and limits are reported as fully as results.
- The report separates what the data establishes from what needs other validation, as set out above.
- Authors, verifier, auditor and reviewer are different employees, and the collaboration record shows it.
- `python3 tools/validate_repo.py` and `python3 tools/validate_research_readiness.py` are run and their output reported as it is.

### Stop conditions

- No new benchmark run.
- No benchmark restart.
- No new model download.
- No model training.
- No architecture implementation.
- No model selection.
- No hardware selection.
- No threshold changes.
- No ADR approval.
- No commit or push.
- Any missing required evidence is reported as missing.

The assignment ends when the report and records are complete, or when a required input is found missing.

### Founder approval

Required before RA-0001 begins. Separately required for: any eventual model decision; any reference-machine decision; any ADR approval; any change to a provisional threshold; any new benchmark run.
