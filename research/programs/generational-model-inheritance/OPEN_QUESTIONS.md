# Open Questions — Generational Model Inheritance

**Date:** 2026-11-30
**Status: NOT STARTED — RESEARCH PENDING.** No inheritance mechanism has been researched, no scientific source has been reviewed for this programme, no approach is recommended, and nothing has been built, trained or merged. Research starts only when the founder authorizes it.

## For the founder, before research is authorized

| # | Question |
|---|---|
| 1 | Under the approved architecture (ADR-0001) individuals have no neural parameters of their own; they share one model. Neural model inheritance therefore depends on the Phase 2 experiment on individual trainable components (E-04). Should that experiment be brought forward, or should neural inheritance be researched as contingent on it? |
| 2 | Generational creation is a later gated feature (FD-010). Does this programme change only the research order, or the roadmap? |
| 3 | What compute may the programme use, given that the only measured machine has two physical cores? |
| 4 | Which research assignment starts the programme, and with which specialists? |
| 5 | Should the draft candidate requirements in `docs/specifications/GENERATIONAL_MODEL_INHERITANCE_SPECIFICATION.md` go forward as a change proposal before research, or only after it? |

## For the research itself

| # | Question | Status |
|---|---|---|
| 6 | Which inheritance channels can be studied with state-based individuals, and which cannot? | not investigated |
| 7 | What is "the same individual" and "a new individual" when state or components are derived from others? | not investigated |
| 8 | How is a parent's capability measured well enough to test its retention in a child? | depends on Gate 2 |
| 9 | How is leakage of a parent's private memory into a child detected? | not investigated |
| 10 | What selection rule, if any, decides who becomes a parent, and what does it do to diversity? | not investigated |
| 11 | What generation depth and population limits are appropriate? | not investigated |
| 12 | Which biological terms may be used, and with what disclaimers? | to be added to `docs/specifications/TERM_REGISTRY.md` |

## Note on work stopped

On 2026-11-30 the founder's earlier inheritance directive briefly initiated literature reviews by four employees: R028, R088, R089 and R093. Two completed their reviews before the work was stopped; two were stopped while in progress. The outputs were not used or incorporated into this repository, and nothing in this programme derives from them. The programme itself has not started.
