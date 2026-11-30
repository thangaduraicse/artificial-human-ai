# Next Execution Prompt

**Prepared:** 2026-11-30 · **Contains exactly one proposed research assignment.** It is **PROPOSED — NOT AUTHORIZED** and must not be executed until the founder authorizes it.

State when this was written: the research organization is prepared and no research has been authorized. The CPU benchmark's main pass has raw results for all four candidate models in `benchmarks/results/`; its supplementary pass (Tamil tasks, repeated trials, failure logging) was still running. No model, runtime or reference machine has been selected, and ADR-0002 does not exist.

Why this assignment first: it is bounded, it rests entirely on the project's own measured evidence rather than on new literature, it exercises the whole collaboration cycle with a small team, and its result unblocks the open model and hardware decisions.

---

## Proposed research assignment RA-0001 — CPU baseline evidence analysis

**Research objective.** Establish, from the project's own raw benchmark results, what the available CPU machine can do for the Shared Brain, and state it with its conditions and limits.

**Research question.** On the measured machine (2 physical cores, 15 GiB RAM, no GPU), is the two-brain architecture workable for two individuals with each of the four candidate models, at what sustainable deliberation rate, and with what task quality in English and in Tamil?

**Kind of knowledge sought.** Experimental observation: the project's own measurements. No literature search is part of this assignment.

**Assigned employees (authors).**
- R088 Computer Science Researcher — Local Inference and Learning Systems: lead author of the analysis.
- R092 Evaluation and Benchmarking Researcher: task-quality analysis and failure cases.

**Potential collaborators, to be consulted only if the question requires it.**
- R100 Systems and Performance Engineering: bottlenecks and scaling.
- R007 Research Statistician: run-to-run variation and what the repeated trials can support.
- R044 Tamil Linguistics: whether the Tamil test items are linguistically sound — and to prepare the question for a fluent human reviewer, who alone can settle it.
- R099 Data Governance and Licensing: model licences and checksums.

**Primary sources.** Only these: the raw result files and the model manifest in `benchmarks/results/`; the harness `benchmarks/cpu_baseline.py`; the plan `docs/CPU_BENCHMARK_PLAN.md`; founder decisions D6 and FD-012 in `docs/decisions/DECISION_LOG.md`. If a supplementary result file is missing for a model, the assignment reports that it is missing; it does not rerun or regenerate anything without a separate founder instruction.

**Deliverables.**
1. `docs/CPU_BASELINE_REPORT.md`, written from the raw files only, containing every item FD-012 requires: hardware and operating-system inventory; background load; runtime commit and build flags; model source, checksum and licence; quantization; context length; thread settings; warm and cold runs; repeated trials; RAM and CPU use; latency distribution; throughput; time to first token; concurrent-request performance; task quality in English and Tamil per category; failure cases.
2. A plain statement of viability and of what was not measured (second runtime, quantization comparison, adapter-training cost, human-rated Tamil).
3. The assignment folder `research/assignments/RA-0001/` with the assignment, every consultation, and the collaboration record.
4. A draft `docs/decisions/ADR-0002-shared-brain-model-and-runtime.md` marked Proposed, **only if** all four models have both passes; otherwise a statement of what is missing. It compares candidates on task quality, Tamil and English performance, latency, memory, concurrency, licence and reliability, and does not choose on tokens per second alone.

**Source verifier.** R003 Source Verifier: every number in the report is traced to a raw file.

**Methodology auditor.** R004 Methodology Auditor: whether the conclusions follow from what was measured.

**Independent reviewer.** R008 Reproducibility Auditor, who is not an author or collaborator: checks the report against the raw files and states what would be needed to reproduce it. The independent human reviewer, once appointed, reviews the report before any gate relies on it.

**Human specialist review required.** A fluent Tamil reviewer for the Tamil items and writing samples. Until one has reviewed them, Tamil results are reported as unreviewed.

**Acceptance criteria.**
- Every number in the report is traceable to a raw result file, and R003 confirms it.
- Nothing is estimated, extrapolated to other hardware, or presented as measured when it was not.
- Failures and limits are reported as fully as results.
- Authors, verifier, auditor and reviewer are different employees, and the collaboration record shows it.
- `python3 tools/validate_repo.py` and `python3 tools/validate_research_readiness.py` pass, with their output reported as it is.

**Stop condition.** The report and records are complete, or a required input is found missing.

**Founder approval.** Required to start this assignment. Required again for: the model decision; the reference-machine decision; ADR-0002; any change to a provisional threshold; any new benchmark run. None of these is decided by the assignment.

**Not part of this assignment.** New benchmarks, downloads, model training, implementation, any commit or push.
