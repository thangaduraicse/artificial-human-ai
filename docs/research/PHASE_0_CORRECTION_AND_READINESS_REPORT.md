# Phase 0 Correction and Readiness Report

**Document ID:** AHAP-AUDIT-003 · **Date:** 2026-11-30
**Scope:** a founder-directed, documentation-only correction pass and final readiness review. No research was started, no employee was assigned or activated, RA-0001 was not executed, no benchmark was run or touched, no model or hardware was selected, and nothing was staged, committed or pushed.
**Architecture:** one independent individual brain per entity; one Shared Brain for the population; body, senses and environment are connected subsystems, not a third brain.

Throughout, three things are kept apart: what was **tested**, what is **documented but not demonstrated**, and what is **not implemented**.


> **Update, 2026-11-30 — after this document was written.** The founder approved the employee organization (decision-log entry EO-1): identities and names, roles and specializations, divisions, reporting and delegation structure, the initial cohort of eight, the remaining 92, and permissions and review eligibility. Where the text below says the organization is a draft, proposed or awaiting approval, that is superseded. Everything else stands: no research assignment is authorized, and collaboration is documented but not demonstrated.
---

## A. Executive result

The correction pass is complete, and the repository is ready for founder review.

- Documentation that overstated the position has been corrected in 27 files (list in section I).
- The acceptance criteria are re-graded: **PASS 22, PARTIAL 5, BLOCKED 1, NOT STARTED 0, NOT APPLICABLE 0** of 28. The earlier statement "25 of 28 PASS" is withdrawn.
- The employee organization is marked **DRAFT — AWAITING FOUNDER APPROVAL**.
- Collaboration is described as a documented process that has not been demonstrated.
- RA-0001 is narrowed to an analysis of existing benchmark evidence and remains **PROPOSED — NOT AUTHORIZED — NOT EXECUTED**.
- Both validators pass after the corrections. They check documents and consistency; they prove nothing about scientific correctness, research quality or operational collaboration.

## B. Research-history correction

No research assignment was authorized or carried through into the repository under the Phase 0 readiness task. However, an earlier directive briefly initiated literature reviews by four employees: R028, R088, R089 and R093. Two employees completed their reviews before the work was stopped; two were stopped while in progress. The outputs were not used or incorporated into the repository.

**How this was verified.**

| Check | Result |
|---|---|
| Execution record | The architect's session shows four background research tasks started for R028, R088, R089 and R093 under the founder's earlier inheritance directive. R089 and R093 returned completed reports. R028 and R088 were stopped by the architect when the readiness directive arrived |
| Repository search for retained output | None found. No source record, note, synthesis or programme document contains material from those reviews; a search for terms distinctive to them finds nothing outside the Phase 0 research register, which predates them; no domain or programme has a content subfolder |
| Assignment and work folders | `research/assignments/` holds only the labelled synthetic test; no assignment folder exists for those reviews |

**Outputs that do exist outside the repository — reported, not opened, not evaluated, not deleted.**

| Location | What it is |
|---|---|
| The session's temporary task folder on this machine (four files, one per review, named by task identifier) | Working transcripts of the four tasks |
| The local Claude Code session log for this project, under the user's home directory | Contains the text of the two completed reports, because they were returned to the architect's session |

These are on the founder's machine, outside version control. They have not been incorporated into any research corpus and should not be without a founder-authorized assignment and independent verification.

**Limitation.** The architect cannot establish whether any further copy exists elsewhere — for example in service-side logs of the tool. Beyond the two locations above, the absence of copies is not verified.

**History not rewritten.** The subject line of commit `9b844b8` contains the phrase "research not started". It was left as it is; this section is the accurate statement.

## C. Acceptance-criteria table

Statuses: **PASS** tested and satisfied · **PARTIAL** some parts demonstrated, the whole criterion not · **BLOCKED** verification could not be completed because a dependency or environment was unavailable · **NOT STARTED** no validation performed · **NOT APPLICABLE** outside the approved scope or toolchain.

**Totals: PASS 22, PARTIAL 5, BLOCKED 1, NOT STARTED 0, NOT APPLICABLE 0.**

| # | Criterion | Status | Evidence | Remaining limitation | Founder action required |
|---|---|---|---|---|---|
| 1 | All 100 employees are individually defined | **PASS** | 100 definition files, R001–R100, each with its own mission and responsibilities (readiness validator) | The roster is the architect's draft | Approve or revise the roster |
| 2 | All 100 employees are discoverable | **PASS** | A Claude Code 2.1.332 session start reported 100 of 100 definitions, all unique | Tested by the start-up report only; no employee was invoked | None |
| 3 | All employee identities and IDs are unique | **PASS** | Names and IDs unique; no two definitions share a mission and responsibilities (validator) | Uniqueness of a draft roster | Approve or revise the roster |
| 4 | Eight employees are designated as the initial cohort | **PASS** | Eight definitions and the matrix carry the cohort designation | A proposed cohort; not founder-approved | Approve or revise the initial cohort |
| 5 | The remaining 92 are defined and available | **PASS** | 92 definitions carry DEFINED — NOT IN INITIAL COHORT | Defined; none has been used | Approve or revise the roster |
| 6 | All 100 belong to one collaborative research organization | **PARTIAL** | Every definition has a consultation and collaboration section, and all 100 are in the matrix | Membership is documented. That the 100 operate as one collaborating organization has not been demonstrated | Confirm or revise the collaboration model |
| 7 | The collaboration system is documented and validated | **PARTIAL** | Protocols and templates exist; one synthetic record validates the record format | No real employee-to-employee consultation, no end-to-end research collaboration, no routing through R001 has been demonstrated; no automatic queue or routing is implemented. A synthetic test is not proof of operation | Confirm or revise the collaboration model; authorize a first assignment to exercise it |
| 8 | Employee consultation protocols exist | **PASS** | Consultation protocol with seventeen fields, statuses and rules | Existence only; unused | None |
| 9 | Collaboration matrix is complete | **PASS** | 100 entries, machine-readable and readable, matching the definitions (validator) | Links, expertise labels and review eligibility are a draft | Approve or revise the roster |
| 10 | Research dependency matrix is complete | **PASS** | All 31 domains listed with dependencies | Dependencies are assumptions drawn up before any research | None |
| 11 | Collaboration workflows are documented | **PASS** | Research, synthesis, independent-review and founder-approval workflows exist | Documented only; none has been run | None |
| 12 | Independent review is properly separated | **PARTIAL** | Role separation is documented; every matrix entry carries the independence condition; the validator checks assignment records | No enforcement at run time; never exercised on real work; no independent human reviewer appointed | Appoint the independent human reviewer |
| 13 | Disagreement management is defined | **PASS** | Disagreement protocol exists | Defined only; unused | None |
| 14 | Founder approval workflow is defined | **PASS** | Founder approval workflow exists | Defined only | None |
| 15 | All 31 research domains are documented | **PASS** | 31 READMEs with the eleven required parts, all marked NOT STARTED (validator) | Scope and questions are drafts; no research content | None |
| 16 | Research templates are complete | **PASS** | Twelve templates with the sixteen common fields (validator) | Unused | None |
| 17 | Research governance is complete | **PASS** | Lifecycle, ten kinds of statement, roles, ten-stage research-to-product path | Documented only | None |
| 18 | Claude Code configuration is validated | **PARTIAL** | Tested: agent discovery (100 of 100), skill discovery (4 of 4), settings JSON validity, no warnings for project files | **Not verified:** whether `CLAUDE.md`, `AGENTS.md` and the rules files are loaded. The test session was not logged in. Needs an authenticated interactive session | Run `/memory` in an interactive session, or ask for it to be checked |
| 19 | Codex instruction compatibility is validated | **BLOCKED** | `AGENTS.md` exists as a pointer to the shared rules and does not conflict with `CLAUDE.md` | Run-time compatibility with Codex is unverified: Codex is not installed here, and whether it is an approved tool is an open founder decision. It has been neither approved nor rejected | Confirm the approved toolchain and decide whether Codex is supported |
| 20 | Security and privacy boundaries are documented | **PASS** | Settings deny rules; least-privilege tool profiles; governance and security rules (validator) | Read-deny rules are best-effort against shell commands; not reviewed by a security specialist | None |
| 21 | Research-to-product governance is complete | **PASS** | Ten stages with owner, artefact and gate | Documented only | None |
| 22 | Generational inheritance programme is prepared but not started | **PASS** | Six programme files and the draft framework marked NOT STARTED — RESEARCH PENDING; no research content filed | The programme documents were written without research; literature reviews started under the earlier directive were not used | None now |
| 23 | Repository validation passes | **PASS** | Both validators pass; output in the validation section | Consistency checks only; they prove nothing about scientific correctness or operation | None |
| 24 | Existing requirements and decisions remain traceable | **PASS** | 708 master IDs and 37 founder-decision requirements with one row each; master byte-identical; every recorded decision present | None found | None |
| 25 | No scientific research was conducted during this task | **PARTIAL** | No assignment was authorized or carried into the repository; no research output is in the repository | An earlier directive briefly initiated literature reviews by R028, R088, R089 and R093; two completed, two were stopped. So research activity did occur that day, although not under the readiness task and with no output incorporated | Decide what should be done with the unused outputs outside the repository |
| 26 | No model development was started | **PASS** | No training, merging, generation or download in the readiness task | None found | None |
| 27 | No benchmark was disrupted | **PASS** | No benchmark was started, stopped or modified during the readiness task; the supplementary pass kept running | Earlier, before the readiness task, the architect replaced its own stuck wait loop by starting the supplementary pass directly | None |
| 28 | No commit or push was performed | **PASS** | The readiness task itself left its changes uncommitted | The founder afterwards instructed a commit (`9b844b8`), and the remote now matches it | None |

Many PASS entries are for criteria of the form "is documented" or "exists". For those, PASS means the document exists and is consistent — not that what it describes works.

## D. Employee organization

**EMPLOYEE ORGANIZATION STATUS: DRAFT — AWAITING FOUNDER APPROVAL**

| Item | State |
|---|---|
| Employee definitions | 100 present, R001–R100, IDs and names unique (validated) |
| Proposed divisions | 10: D01 Research Governance and Integrity (10); D02 Brain and Mind Sciences (14); D03 Life and Body Sciences (9); D04 Human Development and Education (8); D05 Language and Communication (7); D06 Formal and Natural Sciences (8); D07 History, Culture and Belief (14); D08 Arts and Expression (7); D09 Society and Institutions (10); D10 Computing, Engineering and Safety (13) |
| Proposed initial cohort | 8: R001 Chief Research Orchestrator, R002 Research Librarian, R003 Source Verifier, R004 Methodology Auditor, R011 Cognitive Science Researcher, R034 Human Development Researcher, R060 Tamil Language and Culture Researcher, R088 Computer Science Researcher — Local Inference and Learning Systems |
| Remaining | 92, marked DEFINED — NOT IN INITIAL COHORT |
| Collaboration responsibilities | Present in every definition |
| Authorized to begin research | None |

Awaiting founder approval: employee identities and names; roles and specializations; divisions; reporting and delegation structure; the initial cohort of eight; the remaining 92; employee permissions and review eligibility. No employee was renamed, no division redesigned and no new roster invented in this pass.

## E. Collaboration capability

| Capability | Status |
|---|---|
| 100 employee definitions | Defined; founder approval pending |
| Employee specialization and collaboration responsibilities | Documented |
| Employee discovery | Tested to the extent of the recorded Claude Code checks: a session start reported all 100 definitions |
| Consultation request format | Implemented as documentation and templates |
| Consultation response format | Implemented as documentation and templates |
| Mediated routing through R001 | Documented; real operation not demonstrated |
| Employee-to-employee consultation | Not yet demonstrated end to end |
| Collaborative synthesis | Not yet demonstrated through a real assignment |
| Independent review workflow | Documented; operational execution not demonstrated |
| Automatic consultation queue | Not implemented |
| Automatic routing | Not implemented |
| Autonomous employee collaboration | Not demonstrated |

| Category | What it covers |
|---|---|
| Implemented as documentation | Protocols, workflows, governance, templates, the matrix, a collaboration section in each definition |
| Tested | Record formats, on one synthetic record; consistency of the matrix with the definitions; discovery of the definitions |
| Untested operational behaviour | Routing by R001, consultation between employees, synthesis from several specialists, independent review, disagreement handling, founder approval requests |
| Not implemented | Any queue, automatic routing or run-time enforcement of reviewer independence |

In the present Claude Code configuration, subagents do not hold open conversations with each other and only R001 can start other employees. The organization is not an autonomous multi-agent research company with proven collaboration; it is a prepared structure.

## F. Toolchain

| Item | State |
|---|---|
| Current working toolchain | Claude Code (founder decision RO-13) |
| Agent discovery | Tested: 100 of 100 reported at session start by Claude Code 2.1.332 |
| Skill discovery | Tested: 4 of 4 |
| Settings | Valid JSON; deny rules only |
| Instruction-file loading | **Not verified.** The test session was not logged in. Needs an authenticated interactive session (`/memory`) |
| `AGENTS.md` | A short pointer to the shared rules; no rules duplicated; imported by `CLAUDE.md` |
| Codex | Not installed here; run-time compatibility **not verified**; neither approved nor rejected. An open founder decision |
| Master document | Still names Codex as the implementation tool. Not edited. A versioned amendment is a proposed founder action once the toolchain is confirmed |

## G. RA-0001

**RA-0001 WAS NOT EXECUTED.** Status: **PROPOSED — NOT AUTHORIZED — NOT EXECUTED**. Full text: `docs/planning/NEXT_EXECUTION_PROMPT.md`.

| Aspect | Revised content |
|---|---|
| Objective | An auditable analysis of the existing CPU benchmark results for the four candidate models: what was measured, what the raw results support, what is unmeasured, what further evidence decisions would need |
| Question | What the existing raw results establish about performance, resource consumption, reliability and measured task quality on the recorded CPU environment, and what remains unanswered |
| Removed from scope | Any claim about the viability of the two-brain architecture; drafting an ADR |
| Evidence | Only the raw result files and manifest in `benchmarks/results/`, `benchmarks/cpu_baseline.py`, `docs/CPU_BENCHMARK_PLAN.md`, and decisions D6 and FD-012 |
| Deliverable | `docs/CPU_BASELINE_REPORT.md` with twenty listed items, each reported only where raw evidence exists; gaps marked NOT RECORDED, NOT MEASURED, RAW RESULT MISSING, NOT VERIFIED or HUMAN REVIEW PENDING |
| Not established by benchmarks | Memory isolation between individuals; Shared Brain behaviour across individuals; identity preservation; two-person concurrent deliberation; long-term development; inheritance; collaboration between entities; viability of the whole system |
| Model comparison | Permitted across the four candidates on several measures; never on tokens per second alone. No selection |
| Tamil | Unreviewed until a fluent human reviewer has evaluated items and writing samples |
| Proposed roles | R088 lead; R092 task quality; R100, R007, R044, R099 consulted if needed; R003 source verification; R004 methodology; R008 independent reproducibility review. All match existing definitions. None assigned or contacted |
| Stop conditions | No new run, restart, download, training, implementation, model or hardware selection, threshold change, ADR approval, commit or push; missing evidence reported as missing |
| Approval | Founder authorization to begin; separate founder approval for any model, machine, ADR, threshold or new benchmark decision |

**Evidence limitation known now.** Raw result files present when this was written: gemma-4-E2B-it-Q4_0.gguf.json, granite-4.0-micro-Q4_K_M.gguf.json, models_manifest.json, Qwen3-1.7B-Q8_0.gguf.json, Qwen3-4B-Q4_K_M.gguf.json, Qwen3-4B-Q4_K_M.gguf.supplement.json. The supplementary pass had produced a file for one model only, so Tamil results, repeated trials and item-level failures exist for one of four models unless the running pass completes.

## H. Inheritance programme

Unchanged in substance: **NOT STARTED — RESEARCH PENDING**. The founder's long-term concept, Model A + Model B → Model C, is recorded as a research vision, not as an established scientific or engineering result. No literature was reviewed for it, no scientific conclusion was added, no inheritance architecture is recommended, and it is not an implementation task. The one edit in this pass replaced its note about the stopped literature work with the precise wording of section B.

## I. Git review

| Item | Value |
|---|---|
| Branch | `main` |
| HEAD | `9b844b8 Prepare the collaborative research organization; research not started` |
| Local against remote, as last fetched | identical |
| Uncommitted changes when the pass began | **None.** The 188-file change set of the readiness task had already been committed as `9b844b8` on the founder's instruction (189 files, including one benchmark result file) and the remote matches it |
| Uncommitted changes now | 27 files, all from this correction pass; nothing staged |

Because there was no uncommitted change set to review, the diff of commit `9b844b8` was reviewed instead.

**Scope of that review.** By area and by targeted checks, not by reading all 10,457 inserted lines. Most of those lines were generated from templates the architect wrote; the templates were read, the generated output was sampled and checked mechanically. This is not a complete line-by-line review.

| Check on commit `9b844b8` | Result |
|---|---|
| Master requirements, traceability matrix, acceptance tests, approved ADRs, archive, architecture, data and safety specifications, roadmap, benchmark harness, settings, ignore rules, repository validator | None touched |
| Decision log | Lines added only; none removed |
| 100 employee definitions | Lines added only (the collaboration section); no frontmatter, name or ID changed |
| 31 domain READMEs | Rewritten to a longer format; all 302 earlier research questions, employee lines and section openings are present in the new versions |
| Provisional thresholds | Unchanged: 19 markers |
| Benchmark files | One raw result file added; harness and existing results untouched |
| Secrets, credentials, e-mail addresses, binaries, large files | None |

| Risk | Finding |
|---|---|
| **High** | None found |
| **Medium** | (1) The roster, matrix links and review eligibility were generated from the architect's draft and are unreviewed. (2) Several documents described the position more favourably than the evidence — corrected in this pass. (3) `AGENTS.md` said no other tool was approved, which pre-empted the open Codex question — corrected. (4) The draft inheritance specification carries candidate requirement IDs that are not requirements; it is labelled so, and could be mistaken for approved scope |
| **Low** | (1) A large amount of generated documentation with repeated passages. (2) A synthetic test record lives under the assignments folder, labelled. (3) The readiness validator's live-discovery check is skipped unless given a session record |
| **Needing founder attention** | The commit subject of `9b844b8`; the unreviewed draft organization; the unused review outputs outside the repository |

The changes of commit `9b844b8` and of this pass appear confined to Phase 0 readiness documentation and tooling.

**Files changed or created in this pass**

```text
 M .claude/rules/engineering.md
 M AGENTS.md
 M CLAUDE.md
 M README.md
 M docs/decisions/DECISION_LOG.md
 M docs/planning/NEXT_EXECUTION_PROMPT.md
 M docs/planning/RESEARCH_STARTUP_GUIDE.md
 M docs/research/RESEARCH_PLATFORM_READINESS_AUDIT.md
 M research/organization/AGENT_REGISTRY.md
 M research/organization/COLLABORATION_MATRIX.md
 M research/organization/EMPLOYEE_COLLABORATION_PROTOCOL.md
 M research/organization/EMPLOYEE_CONSULTATION_PROTOCOL.md
 M research/organization/FOUNDER_APPROVAL_WORKFLOW.md
 M research/organization/INDEPENDENT_REVIEW_WORKFLOW.md
 M research/organization/ORGANIZATION_CHART.md
 M research/organization/RESEARCH_DEPENDENCY_MATRIX.md
 M research/organization/RESEARCH_DISAGREEMENT_PROTOCOL.md
 M research/organization/RESEARCH_GOVERNANCE.md
 M research/organization/RESEARCH_METHODOLOGY.md
 M research/organization/RESEARCH_ORGANIZATION_READINESS.md
 M research/organization/RESEARCH_QUEUE.md
 M research/organization/RESEARCH_REVIEW_PROTOCOL.md
 M research/organization/RESEARCH_SYNTHESIS_WORKFLOW.md
 M research/organization/RESEARCH_WORKFLOW.md
 M research/organization/collaboration_matrix.json
 M research/programs/generational-model-inheritance/OPEN_QUESTIONS.md
?? docs/research/PHASE_0_CORRECTION_AND_READINESS_REPORT.md
```

## J. Validation

Run after the corrections, with the validators unmodified in this pass.

`python3 tools/validate_repo.py`

```text
PASS  every master requirement ID has exactly one traceability row  [708 master IDs]
PASS  every founder-decision requirement has exactly one traceability row, numbered without gaps  [37 FDR IDs]
PASS  no duplicate or unknown rows in the traceability matrix
PASS  all acceptance-test references resolve; no duplicate test IDs  [131 tests defined]
PASS  acceptance-test count is the recorded baseline
PASS  all issue references (C-, U-, G-) resolve  [46 issues defined]
PASS  all ADR references resolve; no blocked ADR has been created  [4 ADR files; not yet due: ADR-0002, ADR-0003, ADR-0004, ADR-0008]
PASS  all documentation paths and relative Markdown links resolve from the repository root  [pending by decision: ADR-0002-shared-brain-model-and-runtime.md, CPU_BASELINE_REPORT.md, models_manifest.json]
PASS  no three-brain terminology outside the archive and labelled historical references
PASS  canonical ADR-0001 file is the two-brain one
PASS  master requirements are byte-identical to the last commit and are version 0.3
PASS  archived v0.1 master is version 0.1 and names the current ADR-0001 file (founder decision RO-14)
PASS  100 unique research-employee definitions with valid frontmatter, names, descriptions, tools and required sections  [100 files; combined descriptions 20507 characters, at most about 6835 tokens]
PASS  agent registry agrees with the definition files
PASS  skills and project rules are well formed  [4 skills, 4 rules]
PASS  project settings are valid JSON with the expected deny rules
PASS  CLAUDE.md is concise, states the two-brain invariant, and the engineering rules are in .claude/rules/
PASS  31 approved research domains, each with an individual README and only permitted subfolders; top-level research structure present  [31 domains]
PASS  no research papers or bulk downloads are trackable
PASS  terminology registry: every term has a definition, an existing test and a disclaimer  [33 terms]
PASS  Phase 1 interface specification: eight contracts present; all requirement and test references resolve
PASS  privacy, security and safety requirements each have an acceptance test; hard invariants H-1 to H-7 present
PASS  provisional thresholds are still marked provisional  [19 markers]
PASS  no orphaned documents
PASS  no secrets in tracked or trackable files
PASS  no model binaries or other large files are tracked
PASS  benchmark harness and raw results are in place  [6 raw result files]

27 of 27 checks passed
```

`python3 tools/validate_research_readiness.py`

```text
PASS  [Employees] R001–R100 all exist, exactly 100 individual definitions  (100 files)
PASS  [Employees] names and IDs are unique; file name matches agent name
PASS  [Employees] frontmatter is valid and uses only documented fields
PASS  [Employees] every definition has mission, responsibilities, methodology, evidence, deliverables, permissions, reporting, collaboration, evaluation and escalation sections
PASS  [Employees] initial cohort of eight designated; the other 92 marked DEFINED — NOT IN INITIAL COHORT  (8 cohort, 92 defined)
PASS  [Employees] each employee has an individual mission and responsibilities (no two alike)
PASS  [Employees] registry matches the definition files
PASS  [Employees] collaboration matrix covers all 100, matches the files, and all its references resolve  (100 entries)
PASS  [Employees] readable collaboration matrix lists all 100
SKIP  [Employees] Claude Code discovery (set AHAP_DISCOVERY_JSONL to a session's stream-json output to check)
PASS  [Domains] 31 approved domains, each README documents all eleven required parts; owners and collaborators resolve  (31 domains)
PASS  [Domains] every domain employee is listed by at least one domain
PASS  [Collaboration] protocols, workflows, matrices and templates exist  (22 documents)
PASS  [Collaboration] consultation protocol defines all seventeen fields and supports unanswered, follow-up, multiple-response, disputed and escalated cases
PASS  [Collaboration] request and response templates together carry all seventeen fields
PASS  [Collaboration] collaboration record covers assignment, consultation, evidence, accepted and rejected findings, disagreements and independent checks
PASS  [Collaboration] separation of author, collaborator, source verifier, methodology auditor, independent reviewer and founder is explicit
PASS  [Collaboration] native-tool limitation and the future orchestration interface are documented; no private reasoning is recorded
PASS  [Collaboration] every consultation record on file is complete and its employee IDs resolve  (1 records)
PASS  [Collaboration] in every assignment on file, verifier, auditor and reviewer are not authors; synthetic tests are labelled  (1 assignments)
PASS  [Research infrastructure] twelve research templates exist and each carries the sixteen common fields
PASS  [Research infrastructure] governance distinguishes the ten kinds of statement and defines the ten research-to-product stages
PASS  [Research infrastructure] queue, dataset register, assignments folder and cross-domain indexes exist
PASS  [Research infrastructure] no research assignment is marked authorized or in progress
PASS  [Research infrastructure] generational inheritance programme framework exists and is marked NOT STARTED — RESEARCH PENDING
PASS  [Research infrastructure] no research content has been filed in any domain or programme
PASS  [Documentation] repository validator: references, requirement IDs, ADRs, acceptance tests, terminology, orphans  (27 of 27 checks passed)
PASS  [Documentation] top-level areas are indexed in the README
PASS  [Security] settings JSON is valid and protects secrets, private data, held-out evaluation material and the archive
PASS  [Security] agent permissions follow least privilege: shell only for five measuring roles, delegation only for R001, no agent inherits all tools
PASS  [Security] no secrets, model binaries, papers or protected data are tracked or trackable
PASS  [Security] rules cover untrusted content, protected data, licences, provenance, retention and deletion
PASS  [Architecture] two-brain invariant is stated in the design and instruction documents and in every employee definition
PASS  [Architecture] every recorded founder decision is still present in the decision log
PASS  [Architecture] no approved decision is silently reversed: ADRs approved, blocked ADRs absent, thresholds provisional, no premature baseline report
PASS  [Architecture] both instruction files exist and CLAUDE.md imports AGENTS.md

Employees: 9 of 9 passed
Domains: 2 of 2 passed
Collaboration: 8 of 8 passed
Research infrastructure: 6 of 6 passed
Documentation: 2 of 2 passed
Security: 4 of 4 passed
Architecture: 4 of 4 passed

35 of 35 readiness checks passed
```

Also verified: 100 definitions present with unique IDs; cohort of 8 and remaining 92 consistent across definitions, registry and matrix; matrix matches definitions; 31 domain READMEs present and marked NOT STARTED; inheritance programme marked NOT STARTED — RESEARCH PENDING; master and founder-decision traceability intact; approved ADRs still approved; 19 thresholds still provisional; no benchmark restarted or interrupted; no assignment executed; no research output incorporated.

**Validator observations, reported not hidden.** (1) During the pass the repository validator failed once, correctly, because documents referred to this report before it existed; writing the report resolved it. (2) The readiness validator skips its Claude Code discovery check unless a session record is supplied, so its default run does not re-test discovery. (3) Neither validator can test instruction-file loading, operational collaboration or scientific content.

## K. Remaining founder decisions

No decision is made here on the founder's behalf.

1. ~~Approve or revise the 100-person employee roster.~~ **Decided: approved (EO-1).**
2. ~~Approve or revise the divisions and initial cohort.~~ **Decided: approved (EO-1).**
3. Confirm the approved toolchain and decide whether Codex is supported.
4. Confirm or revise the employee collaboration model.
5. Appoint the independent human reviewer.
6. Arrange a fluent Tamil reviewer.
7. Decide whether to authorize RA-0001.
8. Separately decide later on model, runtime and reference hardware.
9. Resolve any remaining master-document tooling amendment.
10. Review and approve the uncommitted changes before committing or pushing.

Also open from earlier: the wording of the entity-treatment policy (FD-005); what to do with the unused review outputs outside the repository.
