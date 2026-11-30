# Next Execution Prompt

**Prepared:** 2026-11-30 · **Contains exactly one task.** Do not start it until the founder issues it.

State when this was written: the CPU benchmark was **not complete**. The main pass had finished for all four models (Qwen3-4B, Granite 4.0 micro, Gemma 4 E2B, Qwen3-1.7B) and the model manifest was in place. The supplementary pass (Tamil tasks, repeated trials, failure logging) was running and had produced no result file yet. No model, runtime or reference machine has been selected, and ADR-0002 does not exist.

---

## Task: complete the CPU benchmark evidence and write the baseline report

You are the research architect for the Artificial Human AI Platform. Read `CLAUDE.md`, `.claude/rules/`, and founder decisions D6 and FD-012 in `docs/decisions/DECISION_LOG.md` first.

1. **Inspect, do not repeat.** List `benchmarks/results/`. A model has a finished main pass if `<model>.json` exists and a finished supplementary pass if `<model>.supplement.json` exists. Check whether a benchmark process is still running; if it is, wait for it and do not start another.
2. **Run only what is missing.** For any of the four models (Qwen3-4B Q4_K_M, Granite 4.0 micro Q4_K_M, Gemma 4 E2B Q4_0, Qwen3-1.7B Q8_0) without a result file, run that pass for that model only with `benchmarks/cpu_baseline.py` (add `--supplement` for the supplementary pass). Never overwrite or move an existing raw result. Record background load.
3. **Verify the inputs.** Confirm each model file's SHA-256 against `benchmarks/results/models_manifest.json`, and record the runtime commit and build flags.
4. **Write `docs/CPU_BASELINE_REPORT.md`** from the raw result files only. It must contain: hardware and operating-system inventory; background load; runtime commit and build flags; model source, checksum and licence; quantization; context length; thread settings; warm and cold runs; repeated trials; RAM and CPU use; latency distribution; throughput; time to first token; concurrent-request performance; task quality in English and in Tamil per category; and the failure cases. Mark clearly that the Tamil items were not reviewed by a fluent speaker and that the Tamil writing samples are unscored.
5. **State viability plainly**: whether the two-brain architecture is workable on this machine for 2 individuals, what the sustainable deliberation rate is, and what was not measured (second runtime, quantization comparison, adapter-training cost, human-rated Tamil).
6. **Have it checked.** Delegate verification of the report's numbers against the raw files to R008 (reproducibility auditor) and the method to R004 (methodology auditor), and include their findings.
7. **ADR-0002.** Draft `docs/decisions/ADR-0002-shared-brain-model-and-runtime.md` as *Proposed* **only if** all four models have both passes and the report is written. It must compare the candidates on task quality, Tamil and English performance, latency, memory, concurrency, licence and reliability, and must not choose on tokens per second alone. If the evidence is incomplete, do not create it; say what is missing.
8. Update `research/experiments/README.md`, the open items in the decision log and the pending list in `tools/validate_repo.py`; run `python3 tools/validate_repo.py` and report its output as it is.

Do not select a final model or reference machine: that is the founder's decision. Do not change any provisional threshold. Do not invent or estimate a number that was not measured. Do not begin product implementation. Do not commit or push without the founder's instruction.
