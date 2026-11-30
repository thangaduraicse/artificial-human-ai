# CPU Benchmark Plan and Feasibility Research

**Document ID:** AHAP-CPU-001 · **Version:** 0.1 (Phase 0 draft) · **Date:** 2026-11-30
**Status:** Authorized by founder decision D6 (2026-11-30); execution is in progress on the available machine. The report, `docs/CPU_BASELINE_REPORT.md`, will supersede every estimate in §2.3 below; until it exists, nothing here is a measurement and no model or hardware is selected (FD-012). A single smoke-test observation is not a benchmark result.
**Architecture (D4):** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.
**Requirements addressed:** INV-006, CPU-M-001 … CPU-M-006, IBR-008, SBR-010, DATA-009, NFR-001, NFR-009, ATS-015, master §18.1–§18.2, R-002, R-006, open question 16.

Confidence labels used below: **H** read on a primary source during this review; **M** secondary or vendor source; **E** my estimate derived from cited figures. Sources are in `docs/RESEARCH_REGISTER.md` §6.

---

## 1. Reference hardware — founder decision MD-01

Master §18 forbids setting numeric targets before a reference machine is chosen. Two candidates:

| Profile | Machine | Status |
|---|---|---|
| **R-A "floor"** | The machine this review ran on: Intel Xeon Platinum 8488C, 4 virtual CPUs (2 physical cores, 2 threads each), AVX-512 and AMX instruction sets, 15 GiB RAM, Linux 6.8, no GPU, 16 GB free disk | observed with `lscpu` and `free` on 2026-11-30 |
| **R-B "target"** | A 16-core x86 machine with 64 GB RAM and no GPU | hypothetical; the founder would need to name a real machine |

Two physical cores is a very small machine for language-model inference. I recommend benchmarking R-A first because it is available and sets the floor, then deciding whether the MVP reference is R-A or a larger machine. Free disk on R-A allows about two or three model files at once.

---

## 2. What is known

### 2.1 Runtime

`llama.cpp`'s server is the recommended starting runtime (MIT licence). Verified in its current documentation (H):

- several request slots with continuous batching, enabled by default;
- prompt-prefix caching, on by default, with a configurable RAM cache;
- saving and restoring a slot's context to disk;
- per-request selection and scaling of LoRA adapters — with the documented cost that requests using different adapters are **not batched together**;
- output constrained by grammar or JSON schema;
- embedding and reranking endpoints;
- a seed parameter, with the documented caveat that results are **not guaranteed identical across batch sizes**, so prompt caching can change outputs.

Alternatives worth one comparative run each: OpenVINO GenAI (Apache-2.0, Intel-optimised, supports adapters and prefix caching — H) and ONNX Runtime GenAI (constrained decoding and multi-adapter support — M). `bitnet.cpp` with the 2-billion-parameter ternary model is fast and tiny (0.4 GB, H) but its model card states limited non-English support, which rules it out if Tamil matters.

### 2.2 Candidate models

All figures from model cards (H unless marked). None of these cards names Tamil.

| Model | Parameters | Licence | Context | Tool / structured output | 4-bit file size |
|---|---|---|---|---|---|
| Qwen3-4B | 4.0B | Apache-2.0 | 32K | yes | 2.5 GB (official) |
| Qwen3.5-4B | about 4–5B | Apache-2.0 | 262K | yes | not checked |
| Gemma 4 E4B | 4.5B effective | Apache-2.0 | 128K | yes | 4.6 GB (Q4_0) |
| Gemma 4 E2B | 2.3B effective | Apache-2.0 | 128K | yes | not checked |
| Phi-4-mini | 3.8B | MIT | 128K | yes | not checked |
| SmolLM3-3B | 3B | Apache-2.0 | 64K | yes | not checked |
| Granite 4.0 micro | 3B | Apache-2.0 | 128K | yes | not checked |
| Llama 3.2 3B / 1B | 3.2B / 1.2B | Llama community licence | 128K | partial | not checked |

Licence matters: Gemma 3 uses Google's own terms and Sarvam-1 and Aya Expanse are non-commercial, so they are excluded from the default list (issue G-15).

**Tamil (issue C-17).** The only small model located that names Tamil is Sarvam-1, which is non-commercial, a completion model rather than a chat model, and has no official quantized release. Its vendor reports general small models scoring 31–38% on a Tamil knowledge benchmark against its own 44% (M). One 2026 benchmark reports Tamil as the weakest of the Indic languages tested even for 30-billion-parameter models (M, snippet only). No independent Tamil evaluation of the candidate models was found. Tamil capability must be measured here before any Tamil-language requirement is scheduled.

### 2.3 Published speeds

| Hardware | Model | Generation, tokens/s | Conf. |
|---|---|---|---|
| Two Xeon 8488C sockets | 8B, 4-bit | 5.1 (configuration unclear; looks low) | H |
| Two EPYC 9334, 24 threads | 8B, 4-bit | 27.8 | H |
| Ryzen AI 5 laptop | Llama 3.2 3B | 23.8 | H |
| Intel N150 mini PC | Llama 3.2 3B | 9.1 | H |
| Raspberry Pi 5 | Llama 3.2 3B | 4.9 | H |
| Intel laptop CPU (different runtime) | Gemma 4 E4B | 17 | H |

Memory bandwidth, not core count, is usually the limit. No published curve was found for how total throughput changes with the number of parallel slots on CPU; assume it is roughly flat until measured.

### 2.4 Quantization

For an 8B model, quality is nearly flat from 16-bit down to 4-bit (average score 69.5 → 69.2) and falls at 3-bit (68.1 → 65.5) (H). Smaller models lose more at 4-bit (H). Working rule until measured: 4-bit is the floor for 3–4B models, 5- or 6-bit for 2B and below, never 3-bit.

### 2.5 Per-individual adapter training on CPU

Two reports only, neither peer-reviewed: a 1B model, 5,000 samples, one epoch in 1.5 hours on 32 server cores (vendor note); a 3B model in about 2.5 hours on a laptop with an unstated dataset size (blog). `llama.cpp`'s own training example describes itself as work in progress. Adapter training is therefore an offline batch job measured in hours, and on R-A it may be impractical. This bears directly on architecture option IB-3.

### 2.6 Everything else is cheap

Symbolic decision cycles and agent-based simulation steps cost microseconds to milliseconds per agent (M). A small embedding model answers in under 10 ms on a server CPU (H, for one model family). The language model is the only CPU bottleneck that matters.

---

## 3. What is not known and must be measured

1. Tokens per second for each candidate model on the reference machine.
2. Total throughput against number of parallel slots.
3. Memory per slot and size of a saved slot file for the chosen model.
4. Whether each candidate produces schema-valid, sensible decisions at the short lengths the controller needs.
5. Tamil quality at 4-bit.
6. Whether adapter training is practical on the reference machine.
7. How much of an individual's context survives in the prompt cache between calls.

---

## 4. Experiments

Each produces an experiment record (master Appendix B) and a report with all 13 fields of master §18.2.

### E-01 — Inference baseline

| | |
|---|---|
| Hypothesis | At least one candidate model completes a 40-token schema-constrained decision from a 1,500-token prompt in a time that allows Gate 1 scenarios to finish within an agreed wall-clock budget on the reference machine. |
| Independent variables | model (§2.2 shortlist); quantization (8-, 5-, 4-bit); thread count; slot count (1, 2, 4); prompt cache on/off |
| Workloads | W1 short decision (1,500 in / 40 out); W2 dialogue turn (1,500 in / 150 out); W3 consolidation summary (3,000 in / 300 out); W4 cached-prefix decision (300 new tokens in / 40 out) |
| Metrics | prompt and generation tokens/s; p50/p95/p99 latency per workload; resident and peak memory; memory per slot; cold and warm start; CPU utilization; failures |
| Controls | fixed build, fixed seed, machine otherwise idle, 3 repetitions |

### E-02 — Capability floor

| | |
|---|---|
| Hypothesis | A model fast enough in E-01 is also good enough: its schema-constrained proposals are accepted by a deterministic validator at a usable rate. |
| Tasks | (a) structured decision from a state description; (b) plan decomposition checked against action schemas; (c) question answering from supplied memory records, including unanswerable questions; (d) summarization with source links; (e) Tamil comprehension and generation rated by a fluent reviewer |
| Metrics | validator acceptance rate; answer accuracy; unsupported-claim rate; abstention on unanswerable items; Tamil rubric score — each reported per model and quantization beside its E-01 speed (CPU-M-004) |

### E-01b — Population scaling

Simulated controllers for 1, 2 and 10 individuals issue W1 and W4 calls at a fixed deliberation rate. Reports queue wait, fairness and the highest deliberation rate each population size sustains (CPU-M-005, SBR-010).

### E-04a — Adapter training cost (only if the founder wants IB-3 evaluated early)

Train one small adapter for the fastest acceptable model on 500 and 5,000 short samples. Report wall-clock time, peak memory and adapter size.

---

## 5. Setting targets after the baseline

Once E-01 and E-02 are in, the founder and I set, in ADR-0002:

- the reference machine and the Shared Brain model and quantization;
- the wall-clock budget for the Gate 1 scenario set;
- p95 latency bounds for reactive cycles and deliberative calls;
- the sustainable deliberation rate per individual at populations 1, 2 and 10;
- memory ceilings per individual and in total.

Those numbers replace every *(TBD-B)* in `requirements/acceptance-tests/ACCEPTANCE_TESTS.md`.

## 6. Reproducibility settings for benchmark and acceptance runs

Fixed runtime build and model file hash; fixed seed; fixed thread count; a single slot and prompt caching off when bit-level repeatability is being tested; hardware, operating system, runtime and model versions recorded in every report.

## 7. Decision rules agreed in advance

| Outcome | Consequence |
|---|---|
| No candidate meets the Gate 1 budget on R-A | Move the reference to a larger machine, or shrink the model, or lengthen the budget — a founder decision, recorded, not a silent change |
| A model is fast enough but fails E-02 | It is not adopted; quality is not traded away silently (CPU-M-004) |
| No candidate is adequate in Tamil | Tamil-language requirements stay *Research required*; the Tamil cultural package can still proceed in English with Tamil terms, by founder choice |
| Adapter training is impractical on the reference machine | IB-3 is evaluated only as offline research on a larger machine, or deferred |
