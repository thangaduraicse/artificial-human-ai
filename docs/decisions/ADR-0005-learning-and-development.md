# ADR-0005 — Definition of learning; development with a pretrained shared model

**ADR ID:** ADR-0005
**Status:** Approved by the founder on 2026-11-30 (decisions D2 and D3 in `docs/decisions/DECISION_LOG.md`). The mechanisms in §3 are proposals that implement those decisions and are still subject to review.
**Architecture:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain (D4).

## Context

A pretrained shared language model already holds adult language and broad knowledge. The master document requires capabilities to arise through development and learning, not labels (DEV-002, LANG-001, LEARN-003, SKILL-008), and Gate 2 requires "learning and transfer rather than prompt changes alone". Issues C-01 and C-02 in `docs/reviews/PHASE0_ARCHITECT_REVIEW.md`.

## Requirements affected

DEV-002, DEV-006, LANG-001, LANG-003, LEARN-001 … LEARN-007, LEARN-010, SKILL-002, SKILL-008, IMP-002, IMP-003, MEM-006, GEN-006, ATS-006, ATS-007, ATS-011.

## 1. Decision D2 — what counts as learning

Learning is **a durable, experience-caused change in an individual's state that improves performance on previously unseen, held-out evaluations.** Five conditions, all required:

1. **Durable** — the change is persisted and survives a restart and a simulated time gap.
2. **Experience-caused** — it is produced by the individual's own recorded experience (a learning activity with a goal, source, method and result), not by a developer editing a prompt or configuration.
3. **Individual** — it is a change in that individual's state; shared model weights and shared knowledge are unchanged.
4. **Held-out improvement against a baseline** — the score rises on items not seen during learning, relative to the individual's own pre-test and to a control individual who did not have the experience.
5. **Removal sensitivity** — when the learned state is removed, the improvement disappears or materially reduces.

**Retrieval is not learning.** Looking up a stored fact and repeating it is retrieval. To count as learning, the improvement must show on items whose answers are *not* stored: new problems that need the learned procedure or concept applied. AT-LRN-09 tests exactly this by scoring stored-answer items and novel-application items separately; only the second counts toward a learning claim.

## 2. Decision D3 — transparency about the pretrained model

1. The platform states, wherever capability or development is described, that the Shared Brain's model carries previously acquired knowledge.
2. Unlocking a capability for an individual is described as **simulated capability unlocking**. It is never represented as infant-level or first-time knowledge acquisition.
3. Every knowledge or capability attribution carries one of three origins, never merged:
   - **inherited capability** — available to the individual from the Shared Brain's model or from its genotype, without any learning event;
   - **acquired knowledge** — the result of a recorded learning activity of that individual, meeting §1;
   - **personal experience** — an episode the individual took part in.
4. Research directions to investigate, none in MVP scope: genuine incremental learning; restricted-access knowledge environments; smaller foundational models. They are tracked in `research/organization/RESEARCH_CANDIDATE_BACKLOG.md` §1.

## 3. Proposed mechanisms that implement the decisions

| Mechanism | What it does | Limit, stated openly |
|---|---|---|
| **Headroom rule** | A task pool may support a learning claim only if the shared model with an empty individual fails most of it (AT-LRN-08). | Restricts what can be called learning to what the model cannot already do. |
| **World-specific knowledge** | Facts, tools, vocabulary and conventions that exist only in the simulated world. The model cannot know them, so acquiring them is genuine for the individual. | The underlying language ability is still inherited. |
| **Capability gating** | The Shared Brain gateway grants a named capability or tool only to an individual with assessment evidence. | Enforceable for discrete services, not for knowledge latent in the model. It is access control, and is labelled as such. |
| **Removal control** | Every learning claim is re-tested with the learned state removed. | — |

## Options considered

(a) The approved definition. (b) Requiring weight-level learning per individual — deferred to experiment E-04. (c) Training each individual's model from scratch — recorded as a research direction; not feasible for useful capability on the available hardware.

## Consequences

- Gate 2 can be passed without changing any model weights, provided the five conditions and the retrieval distinction are met.
- Claims about development are narrower and more defensible.
- Language proficiency (LANG-001) is tracked as tested performance on stated tasks; it is not presented as acquisition.

## Test plan

AT-LRN-01 (gain, control, retention, removal), AT-LRN-02 (transfer), AT-LRN-08 (headroom), AT-LRN-09 (retrieval versus learning), AT-DEV-02 (a label alone unlocks nothing), AT-MEM-04 and AT-LANG-03 (no claimed experience without a record), AT-SAFE-08 (disclosure).

## Revisit trigger

The outcome of E-04; any result from the three research directions; a change of Shared Brain model.
