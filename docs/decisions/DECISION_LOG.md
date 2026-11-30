# Founder Decision Log

**Document ID:** AHAP-DEC-LOG · **Maintained by:** research architect · **Authority:** Founder

Each entry records a founder decision as given, what it changes, and where it is implemented. Entries are append-only; a later decision supersedes an earlier one by reference, never by editing it.

---

## 2026-11-30 — Decisions on the Phase 0 Architecture Review

Source: founder's written response to `docs/reviews/PHASE0_ARCHITECT_REVIEW.md` §7.1.

| ID | Subject | Outcome |
|---|---|---|
| D1 | Individual brain architecture | **Approved** |
| D2 | Definition of learning | **Approved** |
| D3 | Pretrained model and artificial development | **Approved** |
| D4 | Brain architecture (two brains, no third) | **Confirmed** |
| D5 | Roadmap changes | **Approved in principle** — final approval pending the detail in the annex below |
| D6 | CPU benchmarking | **Approved** |
| D7 | Independent reviewer | **Open** |
| D8 | Master document corrections | **Approved** |

### D1 — Individual brain architecture: APPROVED

**Decision.** State-based individuality for the first prototype. Each individual must have a genuine independent cognitive controller, not merely a different prompt or persona, with:

1. independent cognitive state;
2. private typed memory;
3. independent goals and intentions;
4. independent decision history;
5. individual learning and procedural state;
6. independent identity and developmental history.

Private neural parameters, adapters and other individual-specific trainable components are to be investigated as a Phase 2 experiment.

**Effect.** ADR-0001 moves from Proposed to Approved (option IB-2 + SB-1). The six properties become acceptance conditions: each maps to a store in `docs/DATA_AND_MEMORY_MODEL.md` §3 and is covered by AT-IB-01, AT-IB-02, AT-ID-02 and AT-MEM-02. Experiment E-04 (Phase 2) carries the investigation of trainable components.

### D2 — Definition of learning: APPROVED

**Decision.** Learning is a durable, experience-caused change in individual state that improves performance on previously unseen, held-out evaluations. The improvement must be measurable against an appropriate baseline and should disappear or materially reduce when the relevant learned state is removed. Information retrieval is to be distinguished from genuine state-changing learning.

**Effect.** Recorded as ADR-0005 §1. AT-LRN-01 already carries the held-out test, the control individual and the removal control. A new test, AT-LRN-09, separates retrieval from state-changing learning.

### D3 — Pretrained model and artificial development: APPROVED

**Decision.** Be scientifically transparent that a pretrained shared model carries previously acquired knowledge. Do not represent simulated capability unlocking as genuine infant-level knowledge acquisition. Separate inherited capabilities, acquired knowledge and personal experience. Investigate genuine incremental learning, restricted-access knowledge environments and smaller foundational models as research directions.

**Effect.** Recorded as ADR-0005 §2. A disclosure rule is added to `docs/SECURITY_AND_SAFETY.md` §9. The three-way separation is a field on every knowledge and memory record (`docs/DATA_AND_MEMORY_MODEL.md` §4). Three research items are added to `research/organization/RESEARCH_CANDIDATE_BACKLOG.md` §1.

### D4 — Brain architecture: CONFIRMED

**Decision.** (1) One independent individual brain per AI entity. (2) One common shared brain across the entire population. Body, physiology, sensory systems and artificial environment are separate connected subsystems, not a third brain. The initial two-individual prototype demonstrates Brain A, Brain B and one shared brain. This architecture is to be preserved in every future design document.

**Effect.** Issue C-08 is closed. ADR-0001 states the two-brain architecture without qualification. Every design document carries the statement in its header. The master document's two uses of "three-brain" (§24, §28.1) now contradict a founder decision; correcting them and renaming the ADR file are listed as unresolved matter U-1, because D8 did not explicitly cover wording changes.

### D5 — Roadmap changes: APPROVED IN PRINCIPLE

**Decision.** Move the essential simulation clock, checkpointing, stop controls and resource quotas into Phase 1. Assign ATS-012 and ATS-016 to explicit acceptance gates. Before the roadmap is updated, the founder is to see the complete seven proposed changes with dependencies, risks and gate impacts.

**Effect.** `docs/ROADMAP.md` is **not** updated. The seven changes are set out in the annex below for final approval.

### D6 — CPU benchmarking: APPROVED

**Decision.** Download and evaluate suitable candidate open models and CPU inference runtimes on the available machine (2 physical cores, 15 GiB RAM, no GPU). Verify licences, checksums and source authenticity. Measure actual performance; do not present estimated 16-core figures as measured. Measure model loading time, RAM consumption, tokens per second, time to first token, task latency, concurrent request performance, CPU utilization and actual cognitive task performance. Report whether the proposed architecture is viable on the available hardware.

**Effect.** In progress. The harness is `benchmarks/cpu_baseline.py`; raw results go to `benchmarks/results/`; the report `docs/CPU_BASELINE_REPORT.md` and the viability statement follow when the run completes.

### D7 — Independent reviewer: OPEN

**Decision.** Kept open. Reviewer requirements and responsibilities are to be prepared. The reviewer must be independent of the primary implementation and must critically evaluate the research, architecture and evidence. Claude, Codex or the implementation agent must not be appointed as the sole independent reviewer.

**Effect.** `docs/reviews/INDEPENDENT_REVIEWER_CHARTER.md` prepared. Gate 0 cannot pass until a reviewer is appointed and has reported.

### D8 — Master document corrections: APPROVED

**Decision.** Assign requirement IDs to all normative requirements. Repair incomplete citation metadata. Verify all scientific references. Add the missing human capabilities to a future research candidate backlog. Do not automatically promote all missing capabilities into MVP scope.

**Effect.** Master document revised to v0.2 (change record in its Appendix C). Traceability matrix regenerated. Backlog created; no backlog item is in MVP scope.

### Additional deliverables requested

| Deliverable | Document |
|---|---|
| Data and Memory Architecture Specification | `docs/DATA_AND_MEMORY_MODEL.md` |
| AI Safety, Security and Controlled Autonomy Specification | `docs/SECURITY_AND_SAFETY.md` |
| Reconciliation of roadmap, traceability matrix, acceptance tests and ADRs | see `docs/reviews/PHASE0_ARCHITECT_REVIEW.md` §10 |
| CPU baseline report | `docs/CPU_BASELINE_REPORT.md` — pending |

**Standing instruction.** No product implementation starts until these deliverables and the Phase 0 review are reconciled and the founder has given final review.

---

## Annex to D5 — the seven proposed roadmap changes, for final approval

None removes or weakens a requirement. "Gate impact" lists what a gate must additionally prove.

### Change 1 — Simulation clock, event log and checkpoint/restore move into Phase 1

| | |
|---|---|
| **Master position** | World, time controls and branching are Phase 7 (Gate 7). |
| **Proposed** | Phase 1 builds only the core: an authoritative simulation clock, an append-only event log, and checkpoint and restore of all stores. Pause and single-step come with it. Branching, replay comparison and the full world stay in Phase 7. |
| **Why** | TIME-001 requires simulation time on every memory and event from the first record. Gate 1 requires "persistent checkpoints". IBR-009 requires save, pause, resume and checkpoint. Retro-fitting time into stored records later would mean migrating every record. |
| **Depends on** | Audit log and evaluation harness (built first). Nothing in Phases 2–7. |
| **Is depended on by** | Individual memory, individual brain, every later phase. |
| **Risks** | Phase 1 grows. A clock designed before the world exists may not suit it — mitigated by keeping it to an integer tick, a timeline ID and a checkpoint reference. The timeline/Shared Brain question (C-04) must not be foreclosed — mitigated by storing the knowledge-version pointer in every checkpoint. |
| **Gate impact** | Gate 1 adds AT-TIME-01 and AT-TIME-02. Gate 7 keeps AT-TIME-03 and ATS-014. |

### Change 2 — Stop control, quotas and audit move into Phase 1; ATS-016 is assigned to Gate 1

| | |
|---|---|
| **Master position** | SAFE-001 … SAFE-004 have no phase. ATS-016 (safe stop) is assigned to no gate. |
| **Proposed** | Global stop, per-entity and per-subsystem quotas, the population cap and the tamper-evident audit log are built before any individual runs. ATS-016 becomes a Gate 1 scenario. |
| **Why** | Master §20 says safety is designed in, not added after autonomy. An individual that can run before it can be stopped contradicts INV-007. |
| **Depends on** | Policy engine, audit log. |
| **Is depended on by** | Every component that acts. |
| **Risks** | Phase 1 grows. "What can be stopped in flight" (SAFE-002) must be defined for a model call already running — proposed answer in `docs/SECURITY_AND_SAFETY.md` §6. |
| **Gate impact** | Gate 1 adds ATS-016 and AT-SAFE-01, AT-SAFE-02, AT-SAFE-06. |

### Change 3 — ATS-012 is assigned to Gate 5

| | |
|---|---|
| **Master position** | ATS-012 (culture package) is assigned to no gate; Gate 5 has a prose criterion only. |
| **Proposed** | ATS-012 is the named Gate 5 scenario, alongside the existing prose criterion. |
| **Why** | Every scenario should belong to a gate, or it will never be run. |
| **Depends on** | A named human cultural reviewer and founder choices on tradition, region and community (master §29); measured Tamil capability if the package is to run in Tamil. |
| **Risks** | Gate 5 may be blocked on people rather than engineering. |
| **Gate impact** | Gate 5 adds ATS-012, AT-CULT-01 … AT-CULT-05. |

### Change 4 — Interface stubs for body, need and affect signals in Phase 1

| | |
|---|---|
| **Master position** | Body, needs and affect are Phase 4. IBR-003 requires the individual brain to integrate body state from the start. |
| **Proposed** | Phase 1 defines the typed signal interface and feeds it constant or scripted values. No body, physiology or affect model is built. |
| **Why** | Avoids redesigning the decision cycle in Phase 4. |
| **Depends on** | Individual-brain controller design. |
| **Risks** | An interface designed without a real body may be wrong — mitigated by versioning the interface schema and keeping it to named scalar signals with bounds. Risk of scope creep into building the body early — mitigated by a rule that Phase 1 contains no update rules for these signals. |
| **Gate impact** | None at Gate 1 beyond AT-IB-08 showing the slots in the context trace. If the MVP "should have" (energy and fatigue) is taken, AT-NEED-01 and AT-PHY-03 join the MVP gate. |

### Change 5 — The MVP is defined as a narrow slice through Gates 1–3

| | |
|---|---|
| **Master position** | §30 lists one learning pathway per individual and a basic collaboration task as MVP must-haves. Gate 1 covers neither; they are Gate 2 and Gate 3 material. |
| **Proposed** | Gates 1, 2 and 3 remain as they are. An additional "MVP gate" is declared passed when Gates 1–3 pass on the §30 must-have list: one learning pathway per individual (not the full curriculum engine) and one collaboration task (not the full social system). |
| **Why** | Removes the ambiguity about whether "MVP" means Gate 1 or more. |
| **Depends on** | Gates 1–3. |
| **Risks** | The MVP is later than a reader of §24 alone would expect. Pressure to call Gate 1 "the MVP". |
| **Gate impact** | New MVP gate: ATS-001 … 008, 015, 016 on the narrow slice, with the four-arm comparison. |

### Change 6 — A measured-feasibility step (Phase 0b) before Phase 1 design is frozen

| | |
|---|---|
| **Master position** | Phase 0 includes "CPU hardware baseline" without saying it must be measured. |
| **Proposed** | Phase 0b: measured CPU baseline, capability floor and learning-headroom check. Its results set the numeric thresholds and can change the design. |
| **Why** | Master §18.2 forbids inventing targets before measurement. |
| **Status** | The CPU baseline was authorized by D6 and has been run. The learning-headroom check (E-06) needs task pools that do not exist yet and remains to do. |
| **Risks** | Results from a 2-core machine may be read as the product's limits rather than this machine's. |
| **Gate impact** | Gate 0 adds: baseline report accepted; ADR-0002 decided. |

### Change 7 — Comparison arms are built in Phase 1

| | |
|---|---|
| **Master position** | Open question 19 asks for a comparison with an independent-agent baseline but assigns it to no phase. |
| **Proposed** | Three simple baseline arms are built as test fixtures in Phase 1: one agent at equal compute; persona-prompt agents with a private vector store; the same agents with full history in context. |
| **Why** | The claim "more than a prompt" (IBR-010) is comparative; without the baseline it cannot be tested at Gate 1. |
| **Depends on** | Shared Brain gateway, evaluation harness. |
| **Risks** | Extra work that is not product. A baseline may win — which is information the project needs early. |
| **Gate impact** | Gate 1 evidence must include AT-IB-02 against the baseline arms. |

### Combined effect on Phase 1

Phase 1 becomes larger: safety and audit, clock and checkpoint, gateway, memory, controller, lifecycle, and baseline fixtures. The build order in `docs/ROADMAP.md` §3.2 already reflects this. If the founder prefers a smaller Phase 1, the change that can most safely be deferred is 7 (at the cost of testing IBR-010 only at Gate 2); changes 1 and 2 should not be deferred.

---

## Unresolved matters awaiting the founder (as of the first round; superseded by the open items at the end of the FD-001 … FD-012 entry below)

| # | Matter | Needed for |
|---|---|---|
| U-1 | Correct the master document's two "three-brain" phrases and rename the ADR-0001 file, following D4? (Done under FD-001: now `docs/decisions/ADR-0001-two-brain-boundaries.md`.) | Consistency |
| U-2 | Final approval of the seven roadmap changes above | Updating `docs/ROADMAP.md` |
| U-3 | Appointment of the independent reviewer (D7) | Gate 0 |
| U-4 | Reference machine and Shared Brain model (ADR-0002), in light of the measured baseline | Phase 1 thresholds |
| U-5 | Approval of the thresholds marked *(proposed)* in `requirements/acceptance-tests/ACCEPTANCE_TESTS.md` | Gate 1 |
| U-6 | Timeline branches and the Shared Brain (C-04) | Before Gate 7; checkpoint format in Phase 1 keeps it open |
| U-7 | Deletion, deliberate distortion and the audit log (C-05) | Before Gate 2 |
| U-8 | Entity-treatment policy (G-07): adopt the short precautionary policy in `docs/SECURITY_AND_SAFETY.md` §10? | Before Phase 4 |
| U-9 | Master §29 decisions still open: first language; first world; culture package details and reviewer; economy; generation rules | Their phases |
| U-10 | Whether external models may be used offline to author curricula and test items | Phase 2 task pools |

---

## 2026-11-30 — Founder decisions FD-001 … FD-012 (second round)

Source: founder's document "Founder Decisions — Phase 0 Architecture Review". The founder marked several decisions provisional because the underlying text or benchmark table had not been supplied for review; those statuses are kept exactly.

Label note: FD-001 … FD-012 are these founder decisions. The fourteen decisions listed in master §29 are referred to as MD-01 … MD-14 in the project documents.

| ID | Topic | Decision | Status | Where applied |
|---|---|---|---|---|
| FD-001 | Two-brain terminology | Correct all current normative documents; rename ADR-0001 | **Approved** | Master v0.3 (§24 and Appendix C.4a); `docs/decisions/ADR-0001-two-brain-boundaries.md`; historical mentions labelled superseded |
| FD-002 | Seven roadmap changes | All seven approved, with scope boundaries | **Approved with boundaries** | `docs/ROADMAP.md` §3.1–§3.2; `requirements/acceptance-tests/ACCEPTANCE_TESTS.md` §10; matrix §27 |
| FD-003 | Independent reviewer | Appointment open; qualification criteria set | **Open — founder to appoint** | `docs/reviews/INDEPENDENT_REVIEWER_CHARTER.md` §3 |
| FD-004 | Acceptance thresholds | Kept as provisional experimental targets; not final gate criteria; seven hard invariants set | **Provisional** | `requirements/acceptance-tests/ACCEPTANCE_TESTS.md` §0 rules 10–11 and hard invariants; `docs/SECURITY_AND_SAFETY.md` §20 |
| FD-005 | Entity-treatment policy | Adopted in principle, subject to review of the exact §10 wording | **Conditional approval** | `docs/SECURITY_AND_SAFETY.md` §10 (rewritten to the six points; see amendment record below) |
| FD-006 | Memory distortion and deletion | Forgetting only in the MVP; deletion defined separately; content-free audit | **Approved** | ADR-0007; `docs/DATA_AND_MEMORY_MODEL.md` §6.5, §6.6, §10 |
| FD-007 | Timeline and shared knowledge | Branch-pinned Shared Brain versions; cross-branch promotion by explicit approval | **Approved** | ADR-0006; `docs/DATA_AND_MEMORY_MODEL.md` §11 |
| FD-008 | Language, world, culture | Tamil-first, English supported; bounded fictional Tamil Nadu-inspired world; configurable culture package | **Approved as initial direction** | `docs/ROADMAP.md` Phases 4–5; benchmark includes Tamil tasks |
| FD-009 | Economy | Closed, simulated, non-monetary, in its later phase | **Approved as direction** | `docs/ROADMAP.md` Phase 7 |
| FD-010 | Generational rules | Administrator-authorized, bounded, provenance-preserving, multi-factor inheritance; no self-replication | **Approved as direction** | `docs/ROADMAP.md` Phase 6 |
| FD-011 | Offline external models | Permitted for research and authoring under controls; not a runtime dependency | **Approved with controls** | `docs/SECURITY_AND_SAFETY.md` §19; AT-OBS-07 |
| FD-012 | CPU model and reference machine | No decision until the full reproducible benchmark is complete | **Open — evidence pending** | Benchmark extended; ADR-0002 not written |

The full text of each decision, including every boundary, definition and rule, is the founder's document; the specifications named in the last column carry that text as requirements, and the traceability matrix lists them as FDR-001 … FDR-037.

### FD-005 — amendment record for `docs/SECURITY_AND_SAFETY.md` §10

The founder asked that the existing §10 be compared with the six points of the decision and any amendment recorded.

| Founder's point | First draft of §10 | Action |
|---|---|---|
| 1. Entities described as AI simulations; no claim of life, consciousness, sentience, feeling or legal personhood | Present as a disclaimer in the preamble and in §9, but "legal personhood" was not named | Now rule 1, with legal personhood named |
| 2. No intentional optimizing for simulated suffering, distress or helplessness, as entertainment or to manipulate users | Partly: "no experiment whose purpose is to maximize or prolong a simulated aversive state"; entertainment and helplessness not named | Replaced by the founder's wording as rule 2 |
| 3. Negative states only as bounded, operationally defined states with limits, observability, recovery paths and stop controls | Weaker: "used only where an experiment needs them, with the reason recorded" | Replaced by the founder's wording as rule 3 |
| 4. Emotional expression not used to deceive or coerce users about subjective experience | In §9 rule 6 only | Added as rule 4 |
| 5. Written protocol for severe or prolonged negative states | Absent | Added as rule 5 |
| 6. Self-report distinguished from evidence of subjective experience | In §9 rule 4 only | Added as rule 6 |

Three first-draft rules that the founder's six points do not mention are kept as rules 7–9 for the founder to keep or strike: the archival procedure; in-world deception about the administrator being permitted and recorded; periodic review. **FD-005 remains conditional until the founder has read the text.**

### Open items after this round

| # | Item | Owner |
|---|---|---|
| 1 | Nominate a qualified independent human reviewer (FD-003) | Founder |
| 2 | Review the provisional threshold table; finalize after baseline and reviewer feedback (FD-004) | Founder, reviewer |
| 3 | Read and confirm or amend `docs/SECURITY_AND_SAFETY.md` §10, including rules 7–9 (FD-005) | Founder |
| 4 | Select the first regional and family tradition variant for ATS-012 (FD-008) | Founder |
| 5 | Model and reference-machine decision, after the complete benchmark report (FD-012) | Founder, on the architect's report |
| 6 | Architect-owned design questions that need no founder input yet: contributor consent and de-identification standard; backup retention limit and cryptographic erasure (ADR-0003); activation and decay parameters | Architect, for later review |

---

## 2026-11-30 — Founder approval of the repository reorganization (Phases 3–6)

Source: founder's document "FOUNDER APPROVAL — PROCEED WITH PHASES 3–6". Entries are labelled RO-1 … RO-12 after its sections.

| ID | Subject | Decision | Where applied |
|---|---|---|---|
| RO-1 | Migration | Approved with amendments: four file moves; all other canonical paths kept; master v0.3 byte-identical | `requirements/acceptance-tests/`, `docs/reviews/`, `research/organization/` |
| RO-2 | Research directories | Master §28.1 top-level directories preserved (`literature-notes`, `hypotheses`, `experiments`, `research/datasets-register.md`) beside `research/domains/`; subfolders created only with content; schema enforced by validation | `research/` |
| RO-3 | Primary sources | Records only, with eleven fields; no copyrighted papers or bulk downloads in Git | `research/domains/README.md`; `.gitignore` |
| RO-4 | 100 AI research employees | **Non-negotiable:** all 100 individually defined as Claude Code subagent files with stable IDs R001–R100; eight form the initial cohort; never all launched at once | `.claude/agents/`; `research/organization/AGENT_REGISTRY.md` |
| RO-5 | Domain folders | 31 approved domains, each with its own README; the Tamil culture researcher is not a cultural authority; ATS-012 still needs qualified human cultural review | `research/domains/` |
| RO-6 | README and CLAUDE.md | Rewrite README; shorten CLAUDE.md and import the Codex instruction file (superseded by RO-13) | `README.md`, `CLAUDE.md` |
| RO-7 | Archived v0.1 | Restore the altered ADR file-name line; preserve the archive as evidence | `docs/archive/` — see note below |
| RO-8 | Missing documents | Create the ADR template, datasets register, term registry and Phase 1 interface specification; do not create ADR-0002, 0003, 0004, 0008 or the CPU baseline report | `docs/decisions/ADR-template.md`, `research/datasets-register.md`, `docs/specifications/` |
| RO-9 | Benchmark | Not to be moved, overwritten or disrupted; no premature completion claim or model selection | `benchmarks/` untouched |
| RO-10 | Open founder decisions | Only four remain open: independent human reviewer; final acceptance thresholds; final model; final reference hardware | — |
| RO-11 | Validation | Full validation required; no fabricated success | `tools/validate_repo.py` |
| RO-12 | Completion | Audit document and one next executable task; no commit or push | `docs/research/REPOSITORY_AND_AGENT_ORGANIZATION_AUDIT.md`, `docs/planning/NEXT_EXECUTION_PROMPT.md` |

### Notes recorded with this entry

1. **No roster was supplied.** The founder's instruction refers to approved research divisions and a prior instruction to establish 100 employees. No division list or roster had been given to the architect, so the ten divisions and one hundred roles were drafted by the architect to cover the 31 approved domains. They are open to founder amendment; IDs are stable once approved.
2. **Archive restoration (RO-7) — superseded by RO-14.** The altered ADR file-name line in the archived v0.1 master was restored during the reorganization and then, by the founder's later decision, set to the current file name again. See RO-14.
3. **Automatic renaming.** The ADR-0001 rename was propagated into other files several times during the work by a rename-following text replacement. This is now the intended state (RO-14).
4. **Entity-treatment policy (FD-005)** remains conditional on the founder reading `docs/SECURITY_AND_SAFETY.md` §10; the founder's later list of open decisions does not include it, so it is recorded here as awaiting confirmation rather than as open or closed.
5. **Correction made during validation:** two prose-requirement references in the safety specification pointed to the wrong numbers (PRS-029/030 instead of PRS-028/029) and were corrected. No requirement changed.

### RO-13 — the whole project is done with Claude Code (founder instruction, 2026-11-30)

**Decision.** The entire project, including implementation, is to be completed with Claude Code. Documents that are no longer relevant or required are to be removed.

**Effect.**

- The root AGENTS.md file, which existed to instruct Codex, is removed. Its engineering rules are kept in `.claude/rules/engineering.md`. This supersedes the part of RO-6 that kept Codex instructions in that file.
- `CLAUDE.md` no longer imports it.
- No other document was removed: every remaining document is referenced and in use, and the archive is kept as evidence.
- **Master document:** v0.3 still names OpenAI Codex as the implementation tool and asks for a root file of Codex instructions (its header, §0 and §28). The master was required to stay byte-identical during this work, so it was not edited. Its tooling statements are superseded by this decision and should be corrected in the next founder-approved, versioned amendment.
- **Separation of author and evaluator** (master §4.3) no longer follows from using two tools. It is kept by rule: whoever implements a change does not sign off its evidence, evaluation runs in a separate session, and gates need the independent human reviewer.

### RO-14 — the current ADR-0001 file name is used everywhere, including the archive (founder decision, 2026-11-30)

**Decision.** The founder renamed the ADR-0001 file to `docs/decisions/ADR-0001-two-brain-boundaries.md` and chose to use that name everywhere, including in the archived v0.1 master, in preference to keeping the archive's original line.

**Effect.**

- In `docs/archive/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS_v0.1.md`, line 1583 (the ADR file name in the §28.1 folder tree) carries the current file name. This is the only line in which the archived copy differs from the original v0.1; the original line named the file with the earlier, superseded wording.
- This supersedes RO-7 and Phase 3 item 11 of the reorganization approval for that one line. The rest of the archive is unchanged and remains historical evidence.
- `tools/validate_repo.py` checks that the archive carries version 0.1 and this file name.

---

## 2026-11-30 — Research-readiness directive and the generational inheritance vision

Sources: the founder's directive "Generational Artificial Model Inheritance", followed by the founder's "Final Phase 0 task — research company readiness and collaborative organization". The second is later and governs where the two differ.

| ID | Subject | Decision | Where applied |
|---|---|---|---|
| GI-1 | Long-term vision: Model A + Model B → Model C | Recorded as a research hypothesis and long-term objective. The programme is prepared and marked **NOT STARTED — RESEARCH PENDING**. No inheritance mechanism is researched or recommended, and no model is trained or merged | `research/programs/generational-model-inheritance/README.md`; draft framework `docs/specifications/GENERATIONAL_MODEL_INHERITANCE_SPECIFICATION.md` |
| RR-1 | No research today | No scientific research, literature search, research assignment, model development, model download or new benchmark. This task is repository, organization, governance and validation only | whole repository |
| RR-2 | One collaborating organization | All 100 employees belong to one organization with a formal consultation, review, disagreement and approval system; participation is by expertise, never all 100 by default | `research/organization/EMPLOYEE_COLLABORATION_PROTOCOL.md` and the documents it names; every definition under `.claude/agents/` |
| RR-3 | Separation of roles | Author, collaborator, source verifier, methodology auditor, independent reviewer and founder are distinct for any piece of work | `research/organization/RESEARCH_REVIEW_PROTOCOL.md` |
| RR-4 | Research-to-product governance | Research findings never become requirements or Shared Brain knowledge automatically; ten traceable stages, with founder approval | `research/organization/RESEARCH_GOVERNANCE.md` §4 |
| RR-5 | Instruction files for both tools | A root instruction file for other coding agents is kept, as a pointer to the shared rules | `AGENTS.md`; see RO-15 |
| RR-6 | First assignment | Exactly one proposed, not executed | `docs/planning/NEXT_EXECUTION_PROMPT.md` |

### RO-15 — root AGENTS.md kept as a tool-neutral pointer

RO-13 recorded the founder's instruction that the whole project is done with Claude Code, and the Codex instruction file was removed. The readiness directive asks that instruction files for both tools be maintained and that the file not be deleted "if Codex remains an approved implementation tool". These are reconciled without reversing either: **RO-13 remains the tooling decision in force**, and `AGENTS.md` is restored as a short pointer to the rules in `.claude/rules/`, so that any tool reading it follows the same text and no rule is duplicated. `CLAUDE.md` imports it. **Open for the founder:** whether Codex remains an approved implementation tool. The master document still says it is.

### Disclosure — literature work started and stopped

Under the first of the two directives, which asked for research into inheritance mechanisms, four research employees (R028, R088, R089, R093) were started on literature reviews. The second directive, prohibiting research today, arrived while they were running. Two had already finished and two were stopped. **None of their output was used, and none is in this repository.** The programme is recorded as not started. If the founder later authorizes the programme, that work is to be redone or independently verified under the research workflow, not taken on trust.

---

## 2026-11-30 — Phase 0 correction pass (founder-directed, documentation only)

Source: the founder's "Phase 0 corrections and final readiness review". This entry records corrections to how the repository describes itself. It changes no decision above, and earlier entries are left as written.

| ID | Correction | Where applied |
|---|---|---|
| CP-1 | **Research history stated precisely.** No research assignment was authorized or carried through into the repository under the Phase 0 readiness task. However, an earlier directive briefly initiated literature reviews by four employees: R028, R088, R089 and R093. Two employees completed their reviews before the work was stopped; two were stopped while in progress. The outputs were not used or incorporated into the repository. Statements that "research has not started" are replaced by this. | readiness audit, readiness summary, startup guide, queue, programme open questions, README |
| CP-2 | **Acceptance criteria re-graded** with the statuses PASS, PARTIAL, BLOCKED, NOT STARTED, NOT APPLICABLE. A synthetic format test is no longer counted as proof of operational collaboration. | `docs/research/PHASE_0_CORRECTION_AND_READINESS_REPORT.md` section C; readiness audit |
| CP-3 | **Employee organization marked DRAFT — AWAITING FOUNDER APPROVAL.** The roster, roles, divisions, reporting structure, proposed cohort, permissions and review eligibility are the architect's draft. | organization chart, registry, collaboration matrix (both forms), `CLAUDE.md`, README |
| CP-4 | **Collaboration capability stated as documented, not demonstrated.** No automatic queue or routing exists; mediated routing, employee-to-employee consultation, collaborative synthesis and independent review have not been demonstrated. | collaboration protocol §9 and the documents that point to it |
| CP-5 | **Toolchain.** Claude Code is the current working toolchain (RO-13). Whether Codex is also an approved tool is an open founder decision; it is neither approved nor rejected, and its run-time compatibility is untested. | `AGENTS.md`, engineering rules |
| CP-6 | **RA-0001 narrowed** to an analysis of existing benchmark evidence. It no longer asks whether the two-brain architecture is viable, and it does not draft an ADR. Status: PROPOSED — NOT AUTHORIZED — NOT EXECUTED. | `docs/planning/NEXT_EXECUTION_PROMPT.md`; queue |

Not changed by this pass: the master requirements, approved ADRs, founder decisions, provisional thresholds, the two-brain architecture, employee definitions, domain READMEs, validators, benchmark files. Commit `9b844b8` carries the phrase "research not started" in its subject line; history was not rewritten, and CP-1 is the accurate statement.

Proposed founder action, not taken: a versioned amendment of the master document's tooling wording once the Codex question is decided.

---

## 2026-11-30 — Employee organization approved

Source: the founder's statement "Employee organization - Founder approved."

| ID | Subject | Decision | Where applied |
|---|---|---|---|
| EO-1 | The employee organization | **Approved.** The founder approves the organization as drafted by the architect: employee identities and names (R001–R100); roles and specializations; the ten divisions; the reporting and delegation structure; the initial cohort of eight (R001, R002, R003, R004, R011, R034, R060, R088); the remaining 92 employees; and employee permissions and review eligibility | organization chart, registry, collaboration matrix (both forms), readiness summary, `CLAUDE.md`, README, startup guide |

This supersedes the draft status recorded in CP-3 and the "open to founder amendment" note recorded with RO-4.

**What EO-1 does not decide.** It does not authorize any research assignment; no employee may begin research. It does not change the status of the collaboration process, which remains documented and not yet demonstrated. The architect has read the approval as covering the organization — the seven items above — and **not** as a separate confirmation of the collaboration model, which stays listed as open until the founder says otherwise.

Still open with the founder: the toolchain and Codex; the collaboration model; the independent human reviewer; a fluent Tamil reviewer; whether to authorize RA-0001; model, runtime and reference hardware; the master-document tooling amendment; the entity-treatment policy wording; review of the uncommitted changes.

