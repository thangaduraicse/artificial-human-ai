# Datasets Register

**Document ID:** AHAP-DATA-REG · **Date:** 2026-11-30
**Requirements:** DATA-001, DATA-002, DATA-006, CREA-004, and the offline-authoring controls of `docs/SECURITY_AND_SAFETY.md` §19.

Every dataset, corpus, model file and task set the project uses is recorded here **before use**. A dataset without a row is not used.

## Fields

| Field | Meaning |
|---|---|
| ID | `DS-nnn`, never reused |
| Name and version | — |
| Kind | model weights · benchmark task set · curriculum · held-out test set · corpus · cultural source collection |
| Source and publisher | official origin; third-party re-uploads are not used |
| Licence | and whether it permits the intended use |
| Checksum | SHA-256 for files |
| Contains personal or sensitive data | yes / no, and how it is protected |
| Location | path, or "not in git" |
| Access | who and what may read it; held-out sets are unreadable by evaluated individuals and agents |
| Provenance of authored items | author or generating model, version, prompt, date, reviewer |
| Used by | experiment or requirement IDs |

## Register

| ID | Name and version | Kind | Source | Licence | Checksum recorded | Sensitive | Location | Used by |
|---|---|---|---|---|---|---|---|---|
| DS-001 | Qwen3-4B, Q4_K_M quantization | model weights | Qwen (publisher's own repository) | Apache-2.0 | yes, matches publisher | no | not in git (`/tmp/models/`; `benchmarks/.work/models` is a link to it) | E-01, E-02 |
| DS-002 | Qwen3-1.7B, Q8_0 quantization | model weights | Qwen (publisher's own repository) | Apache-2.0 | yes, matches publisher | no | not in git | E-01, E-02 |
| DS-003 | Granite 4.0 micro, Q4_K_M quantization | model weights | IBM Granite (publisher's own repository) | Apache-2.0 | yes, matches publisher | no | not in git | E-01, E-02 |
| DS-004 | Gemma 4 E2B, Q4_0 quantization | model weights | converted by the runtime project (ggml-org) | Apache-2.0 | yes, matches publisher | no | not in git | E-01, E-02 |
| DS-005 | CPU baseline task set: 50 English and 52 Tamil checks | benchmark task set | written by the benchmark author, inside `benchmarks/cpu_baseline.py` | project | n/a (in git) | no | `benchmarks/cpu_baseline.py` | E-02 |

Notes:

- Checksums and repository revisions for DS-001 … DS-004 are in the download manifest, which the benchmark copies to `benchmarks/results/` when its main run ends.
- DS-005 is small, was written by the same author as the architecture, and its Tamil items have **not** been reviewed by a fluent Tamil speaker.
- No held-out test set, curriculum or cultural source collection exists yet.
