# ADR-0006 — Timeline branches and the Shared Brain: branch-pinned versions

**ADR ID:** ADR-0006
**Status:** Approved by the founder on 2026-11-30 (decision FD-007 in `docs/decisions/DECISION_LOG.md`). Branching itself is a Phase 7 feature; the parts that must exist from Phase 1 are marked.
**Architecture:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.

## Context

Rewinding or branching a timeline (TIME-002 … TIME-004, WORLD-006) conflicts with a single Shared Brain if knowledge contributed after a checkpoint remains visible in the earlier state. Issue C-04 in `docs/reviews/PHASE0_ARCHITECT_REVIEW.md`.

## Requirements affected

INV-002, SBR-002, SBR-005, SBR-008, TIME-002, TIME-003, TIME-004, WORLD-006, WORLD-008, TCTL-001 … TCTL-008, SAFE-001 … SAFE-004, MEM-009.

## Options considered

(a) One Shared Brain knowledge state shared by all timelines, accepting that later knowledge leaks into earlier states. (b) A wholly separate Shared Brain per timeline. (c) Branch-pinned versions: one Shared Brain whose releases are immutable and numbered, with each timeline branch pinned to exactly one release.

## Decision

Option (c), in the founder's eight rules:

1. Every timeline branch records the exact Shared Brain release it uses.
2. A branch created from a checkpoint starts with the release pinned at that checkpoint.
3. A contribution made in one branch is branch-scoped by default.
4. A branch-specific contribution enters a broader Shared Brain release only through explicit review and promotion, with provenance showing its originating branch and the approval.
5. A Shared Brain update never silently rewrites the historical state of an existing branch. Moving a branch to a later release is an explicit, recorded migration.
6. Entity memories, goals, body state and world state are restored according to the branch checkpoint rules.
7. Platform-level safety controls, permission revocations, deletion decisions and resource limits are outside simulation time and cannot be undone by rewind or branching.
8. Deletion and privacy tombstones propagate across every branch and backup within the defined deletion policy (ADR-0007).

## How "one Shared Brain" is preserved

There is one Shared Brain service, one model, one capability registry and one release history. A release is immutable. Branches differ only in which release they are pinned to and in their own branch-scoped contributions. Two branches pinned to the same release see identical shared knowledge.

## Two planes

| Plane | Contents | Affected by restore or branch |
|---|---|---|
| **Simulation plane** | world state, individual brain stores, branch-scoped contributions, the branch's release pin | yes — restored from the checkpoint |
| **Platform plane** | safety policy, permissions and their revocations, quotas and the population cap, deletion tombstones, the audit log, the Shared Brain release history | **no** — never part of a checkpoint; applies to every branch as it stands now |

On every restore the platform plane is re-applied to the restored state: tombstoned content is purged again and current permissions and quotas take effect.

## Needed from Phase 1

- Every checkpoint manifest records the pinned Shared Brain release (model hash, capability version, knowledge version).
- Checkpoints contain no platform-plane data.
- Restore re-applies tombstones and current policy.

Everything else — creating branches, branch-scoped contributions, promotion, migration — is Phase 7.

## Consequences

- Causal consistency within a branch; branches may diverge.
- Promotion is a second review step in addition to the contribution pipeline.
- A restored branch may be less capable than the present one, because it is pinned to an older release; that is intended and visible in the version triple.
- Exact replay of a branch requires its pinned release to remain available, so old releases cannot be discarded while a branch uses them.

## Test plan

AT-TIME-02 (restore), AT-TIME-03 (branch), AT-TIME-04 (platform plane survives restore; tombstones re-applied), AT-SB-10 (pinning, branch scope, promotion, migration), AT-SB-06 (release and rollback).

## Revisit trigger

Storage cost of retaining old releases; a need for cross-branch comparison that pinning makes awkward.
