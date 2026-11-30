# ADR-0001 — Brain boundaries: individual brain, Shared Brain and connected subsystems

**ADR ID:** ADR-0001
**Title:** Operational boundaries of the individual brain and the Shared Brain
**Status:** Approved by the founder on 2026-11-30 (decisions D1 and D4 in `docs/decisions/DECISION_LOG.md`). Phase 1 design may rely on it. Implementation still waits for the founder's final review of the reconciled Phase 0 deliverables.
**Date:** 2026-11-30
**Approver:** Founder — approved 2026-11-30
**Independent reviewer:** not yet assigned (required by master §4.3 and Gate 0)

## Note on the file name

Founder decision D4 confirms the architecture: one independent individual brain per AI entity, and one common Shared Brain across the entire population. Body, physiology, sensory systems and the artificial environment are separate connected subsystems, **not a third brain**. The initial prototype demonstrates Brain A, Brain B and one Shared Brain. Issue C-08 is closed.

This file keeps the name the master document asked for until the founder instructs otherwise (unresolved matter U-1). The name does not describe the architecture.

## Context

INV-001 requires a small individual brain per entity that is not a persona prompt. INV-002 requires one logical Shared Brain. INV-006 requires CPU-only operation. The master document leaves the implementation of both brains open (open questions 1–4) and warns that "brain" may remain a metaphor (R-001).

## Requirements affected

INV-001, INV-002, INV-003, INV-004, INV-006, IBR-001 … IBR-012, SBR-001 … SBR-012, COG-001, IMP-003, CPU-M-003, MEM-001.

## Options considered

Individual brain: IB-1 persona agent; IB-2 cognitive controller with typed memory; IB-3 controller plus a per-individual neural adapter; IB-4 a personal neural model per individual; IB-5 a classical cognitive architecture per individual.

Shared Brain: SB-1 one general model plus governed stores; SB-2 routed specialists; SB-3 knowledge only; SB-4 external cloud model.

Full descriptions and the eight-criterion comparison are in `docs/ARCHITECTURE_OVERVIEW.md` §3.

## Evidence

Summarised in `docs/ARCHITECTURE_OVERVIEW.md` §2, with sources in `docs/RESEARCH_REGISTER.md`. In brief:

- Persona prompts drift and populations on one model homogenise.
- A controller that filters model output outperforms the model alone in the one direct study located.
- Small models cannot plan reliably; symbolic validation can.
- Learning through stored procedures and cases shows held-out gains without weight changes.
- Per-individual adapters are technically possible on CPU but prevent request batching and are tied to one base model.
- No published population simulation runs on a local CPU model.

Evidence gaps: no study compares IB-2 with IB-3 for individuality; no CPU measurement exists yet for this project.

## Trade-offs

| | IB-2 + SB-1 (recommended) | IB-3 + SB-1 |
|---|---|---|
| Each individual owns neural parameters | no | yes |
| Language-level reasoning happens in | the shared model | the shared model as shaped by the individual's adapter |
| Auditability of individual differences | complete: all in typed state | partial: the adapter is opaque |
| Shared Brain base-model upgrade | individuals unaffected | every adapter must be retrained from stored experience |
| CPU | controller cost negligible | adds offline training hours and loses batching |
| Risk of being "only a prompt" | must be disproved by AT-IB-01 and AT-IB-02 | lower by construction |

## Decision (approved)

1. Adopt the operational definitions of individual brain and Shared Brain in `docs/ARCHITECTURE_OVERVIEW.md` §1.
2. Build Phase 1 on **IB-2 + SB-1**.
3. Keep experience records sufficient to train an adapter later, so that IB-3 remains possible without data loss.
4. Run IB-3 as experiment E-04 in Phase 2 and decide its adoption in ADR-0004 on measured individuality, learning gain, forgetting and CPU cost.
5. Record IB-4 as Deferred, with the revisit condition "a narrow function is identified for which a personal model under 100M parameters is trainable on the reference CPU within an agreed budget".
6. The body, senses, needs, world, society and lifecycle are separate subsystems with typed interfaces to the individual brain. Their interface slots exist from Phase 1 as stubs.

## Founder's answer (decision D1)

State-based individuality is approved for the first prototype. Each individual must have a genuine independent cognitive controller, not merely a different prompt or persona, and must have:

1. independent cognitive state;
2. private typed memory;
3. independent goals and intentions;
4. independent decision history;
5. individual learning and procedural state;
6. independent identity and developmental history.

These six are specified as parts of the individual brain store in `docs/DATA_AND_MEMORY_MODEL.md` §3 and are acceptance conditions for Gate 1. Private neural parameters, adapters and other individual-specific trainable components are investigated as a Phase 2 experiment (E-04).

## Consequences

- The individual brain is small (state measured in megabytes, not gigabytes) and inspectable.
- Individuality claims rest on behavioural tests, and the homogenising pull of one shared model is a standing risk to be measured at every gate (AT-IDN-05).
- "Learning" needs the agreed definition in ADR-0005.
- The controller's rules are hand-built at first; that is a maintenance cost and a place where the system can be brittle.

## Test plan

AT-IB-01 (state-swap), AT-IB-02 (not-a-prompt, with ablations), AT-IB-06 (degraded mode), AT-IB-07 (footprint), AT-SB-02 (no mutation), AT-SB-04 (no pooling or leakage), AT-MEM-02 (isolation), AT-IDN-05 (behavioural distinctness), all against comparison arms A–D.

## What would disconfirm this decision

- AT-IB-02 shows no advantage over the persona-prompt arm B.
- AT-IB-01 shows decisions do not follow state.
- AT-IDN-05 shows individuals converging after interaction despite distinct state.
- The CPU baseline shows the salience-gated design cannot complete the Gate 1 scenarios on the reference machine.

## Revisit trigger

Any disconfirming result above; the outcome of E-04; a change of Shared Brain base model; a founder decision on the question above.
