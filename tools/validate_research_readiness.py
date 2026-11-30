#!/usr/bin/env python3
"""Research-organization readiness checks for the Artificial Human AI Platform.

Run from the repository root:  python3 tools/validate_research_readiness.py
Exit status 0 only if every check passes. Standard library only.

It checks that the organization is prepared. It does not, and cannot, show that any
research finding is correct or that any acceptance test passes.
"""
import glob, json, os, re, subprocess, sys

ORG, TPL, PROG = "research/organization/", "research/templates/", "research/programs/generational-model-inheritance/"
COHORT = {"R001", "R002", "R003", "R004", "R011", "R034", "R060", "R088"}
DOMAINS = ("neuroscience cognitive-science psychology biology human-development language literacy mathematics physics "
           "chemistry geography earth-sciences history archaeology anthropology tamil-culture world-cultures philosophy "
           "religion mythology literature storytelling arts music sociology economics politics law computer-science "
           "engineering professional-knowledge").split()
AGENT_SECTIONS = ["## Mission", "## Responsibilities", "## Research methodology", "## Evidence and citation requirements", "## Expected deliverables",
                  "## Tool permissions", "## Reporting and collaboration", "## Consultation and collaboration protocol", "## Evaluation criteria", "## Escalation conditions"]
DOMAIN_SECTIONS = ["## Purpose", "## Scope", "## Research questions", "## Knowledge boundaries", "## Research employees", "## Collaboration partners and research dependencies",
                   "## Evidence requirements", "## Research deliverables", "## Relationship to the product", "## Related requirements and specifications", "## Human review requirements"]
CFIELDS = ["Collaboration ID", "Requesting employee ID", "Responding employee ID", "Research assignment ID", "Question", "Reason for consultation", "Required expertise",
           "Supporting evidence", "Expected response format", "Priority", "Response", "Sources", "Limitations", "Disagreement or uncertainty", "Status", "Resolution", "Related research documents"]
RFIELDS = ["Research ID", "Research assignment ID", "Author employee ID", "Collaborating employee IDs", "Research question", "Sources and citations", "Findings", "Contradictory findings",
           "Evidence quality", "Limitations", "Open questions", "Product relevance", "Related requirement IDs", "Consultation records", "Review status", "Founder decision status"]
ORG_DOCS = {"collaboration protocol": "EMPLOYEE_COLLABORATION_PROTOCOL.md", "consultation protocol": "EMPLOYEE_CONSULTATION_PROTOCOL.md", "review protocol": "RESEARCH_REVIEW_PROTOCOL.md",
            "disagreement protocol": "RESEARCH_DISAGREEMENT_PROTOCOL.md", "research workflow": "RESEARCH_WORKFLOW.md", "synthesis workflow": "RESEARCH_SYNTHESIS_WORKFLOW.md",
            "independent-review workflow": "INDEPENDENT_REVIEW_WORKFLOW.md", "founder approval workflow": "FOUNDER_APPROVAL_WORKFLOW.md", "governance": "RESEARCH_GOVERNANCE.md",
            "methodology": "RESEARCH_METHODOLOGY.md", "research queue": "RESEARCH_QUEUE.md", "organization chart": "ORGANIZATION_CHART.md", "agent registry": "AGENT_REGISTRY.md",
            "collaboration matrix (readable)": "COLLABORATION_MATRIX.md", "collaboration matrix (machine-readable)": "collaboration_matrix.json",
            "dependency matrix (readable)": "RESEARCH_DEPENDENCY_MATRIX.md", "dependency matrix (machine-readable)": "research_dependencies.json",
            "assignment template": "RESEARCH_ASSIGNMENT_TEMPLATE.md", "collaboration request template": "COLLABORATION_REQUEST_TEMPLATE.md",
            "collaboration response template": "COLLABORATION_RESPONSE_TEMPLATE.md", "collaboration record template": "COLLABORATION_RECORD_TEMPLATE.md",
            "organization readiness": "RESEARCH_ORGANIZATION_READINESS.md"}
TEMPLATES = ["RESEARCH_BRIEF", "PAPER_REVIEW", "EVIDENCE_RECORD", "HYPOTHESIS", "EXPERIMENT_PROTOCOL", "RESEARCH_SYNTHESIS", "RESEARCH_GAP", "DOMAIN_REVIEW",
             "SOURCE_RECORD", "INDEPENDENT_REVIEW", "COLLABORATIVE_RESEARCH", "INTERDISCIPLINARY_REVIEW"]
PROGRAMME = ["README.md", "RESEARCH_CHARTER.md", "RESEARCH_QUESTIONS.md", "OPEN_QUESTIONS.md", "EXPERIMENT_MATRIX_TEMPLATE.md", "ACCEPTANCE_CRITERIA_TEMPLATE.md"]
HUMAN_ROLES = {"FOUNDER", "HUMAN-CULTURAL-REVIEWER", "HUMAN-LANGUAGE-REVIEWER", "HUMAN-LEGAL-REVIEWER", "HUMAN-MEDICAL-REVIEWER", "HUMAN-INDEPENDENT-REVIEWER"}
SHELL_ALLOWED = {"R005", "R008", "R088", "R092", "R100"}   # measurement and validation roles only
DECISIONS = ["### D1 ", "### D2 ", "### D3 ", "### D4 ", "### D5 ", "### D6 ", "### D7 ", "### D8 "] + [f"| FD-{n:03d} |" for n in range(1, 13)] + [f"| RO-{n} |" for n in range(1, 13)] + ["### RO-13", "### RO-14", "### RO-15", "| GI-1 |", "| RR-1 |"]

groups = {}
def check(group, name, problems, detail=""):
    problems = list(problems)
    groups.setdefault(group, []).append((name, problems))
    print(("PASS" if not problems else "FAIL") + f"  [{group}] {name}" + (f"  ({detail})" if detail else ""))
    for p in problems[:12]:
        print(f"        - {p}")
    if len(problems) > 12:
        print(f"        ... and {len(problems) - 12} more")

def read(p):
    return open(p, encoding="utf-8").read() if os.path.exists(p) else ""

def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout

def frontmatter(p):
    t = read(p)
    if not t.startswith("---\n") or "\n---\n" not in t[4:]:
        return None, t
    head, body = t[4:].split("\n---\n", 1)
    fm = {}
    for line in head.split("\n"):
        if not re.match(r"^[A-Za-z_][\w-]*:\s?", line):
            return None, t
        k, v = line.split(":", 1)
        fm[k] = v.strip().strip('"')
    return fm, body

# ---------------- Employee organization
agents = {}
bad_fm, bad_sec, bad_status, names = [], [], [], []
for p in sorted(glob.glob(".claude/agents/**/*.md", recursive=True)):
    fm, body = frontmatter(p)
    if fm is None or not fm.get("name") or not fm.get("description"):
        bad_fm.append(p); continue
    bad_fm += [f"{p}: unsupported frontmatter field {k}" for k in fm if k not in ("name", "description", "tools", "model")]
    cell = lambda label: (re.search(r"^\| " + label + r" \| (.+?) \|$", body, re.M) or [None, ""])[1]
    eid = cell("Employee ID")
    agents[eid] = {"path": p, "name": fm["name"], "tools": [t.strip() for t in fm.get("tools", "").split(",")], "status": cell("Status"), "division": cell("Division"), "body": body, "desc": fm["description"]}
    names.append(fm["name"])
    bad_sec += [f"{p}: missing {s}" for s in AGENT_SECTIONS if s not in body]
    want = "INITIAL COHORT" if eid in COHORT else "DEFINED — NOT IN INITIAL COHORT"
    if cell("Status") != want:
        bad_status.append(f"{p}: status {cell('Status')!r}")
expected = [f"R{n:03d}" for n in range(1, 101)]
check("Employees", "R001–R100 all exist, exactly 100 individual definitions", [f"missing {e}" for e in expected if e not in agents] + ([] if len(agents) == 100 else [f"{len(agents)} definitions"]), f"{len(agents)} files")
check("Employees", "names and IDs are unique; file name matches agent name", [n for n in set(names) if names.count(n) > 1] + [a["path"] for e, a in agents.items() if os.path.basename(a["path"]) != a["name"] + ".md" or not a["name"].startswith(e.lower() + "-")])
check("Employees", "frontmatter is valid and uses only documented fields", bad_fm)
check("Employees", "every definition has mission, responsibilities, methodology, evidence, deliverables, permissions, reporting, collaboration, evaluation and escalation sections", bad_sec)
check("Employees", "initial cohort of eight designated; the other 92 marked DEFINED — NOT IN INITIAL COHORT", bad_status, f"{sum(1 for a in agents.values() if a['status'] == 'INITIAL COHORT')} cohort, {sum(1 for a in agents.values() if a['status'].startswith('DEFINED'))} defined")
bodies = [re.sub(r"R\d{3}", "", a["body"].split("## Research methodology")[0]) for a in agents.values()]
check("Employees", "each employee has an individual mission and responsibilities (no two alike)", [] if len(set(bodies)) == len(bodies) else ["two definitions share the same mission and responsibilities"])
reg = dict(re.findall(r"^\| (R\d{3}) \|.*`(\.claude/agents/[^`]+)` \|$", read(ORG + "AGENT_REGISTRY.md"), re.M))
check("Employees", "registry matches the definition files", [e for e, a in agents.items() if reg.get(e) != a["path"]] + ([] if len(reg) == 100 else [f"registry lists {len(reg)}"]))
try:
    mx = json.load(open(ORG + "collaboration_matrix.json"))["employees"]
except Exception as ex:
    mx = []; check("Employees", "collaboration matrix is valid JSON", [str(ex)])
by = {m["employee_id"]: m for m in mx}
bad = [f"{e}: not in matrix" for e in expected if e not in by] + [f"{e}: not a defined employee" for e in by if e not in agents]
for e, m in by.items():
    a = agents.get(e)
    if not a: continue
    if m["definition"] != a["path"] or m["agent_name"] != a["name"]: bad.append(f"{e}: definition path or name differs from the file")
    if m["initial_cohort"] != (e in COHORT): bad.append(f"{e}: cohort flag wrong")
    if not a["division"].startswith(m["division"]): bad.append(f"{e}: division differs")
    for k in ("title", "primary_expertise", "consultation_capabilities", "collaborators", "independent_review", "restrictions", "escalation_path"):
        if not m.get(k): bad.append(f"{e}: matrix field {k} empty")
    bad += [f"{e}: collaborator {c} unknown" for c in m["collaborators"] if c not in agents] + ([f"{e}: lists itself as collaborator"] if e in m["collaborators"] else [])
    bad += [f"{e}: escalation target {x} unknown" for x in m["escalation_path"] if x not in agents and x not in HUMAN_ROLES]
    if m["escalation_path"][-1] != "FOUNDER": bad.append(f"{e}: escalation path does not end at the founder")
    if "did not author" not in m["independent_review"].get("condition", ""): bad.append(f"{e}: review eligibility lacks the independence condition")
    bad += [f"{e}: definition does not name collaborator {c}" for c in m["collaborators"] if c not in a["body"]]
check("Employees", "collaboration matrix covers all 100, matches the files, and all its references resolve", bad, f"{len(by)} entries")
md = read(ORG + "COLLABORATION_MATRIX.md")
check("Employees", "readable collaboration matrix lists all 100", [e for e in expected if f"| {e} |" not in md])
disc = os.environ.get("AHAP_DISCOVERY_JSONL", "")
if disc and os.path.exists(disc):
    found = set()
    for line in open(disc):
        try:
            o = json.loads(line)
        except ValueError:
            continue
        if o.get("type") == "system" and o.get("subtype") == "init":
            found = {a for a in (o.get("agents") or []) if re.match(r"r\d{3}-", str(a))}
    check("Employees", "Claude Code discovery: all 100 reported by a real session start", sorted(set(names) - found), f"{len(found & set(names))} of 100 discovered")
else:
    print("SKIP  [Employees] Claude Code discovery (set AHAP_DISCOVERY_JSONL to a session's stream-json output to check)")

# ---------------- Research domains
deps = json.load(open(ORG + "research_dependencies.json"))["domains"] if os.path.exists(ORG + "research_dependencies.json") else {}
bad = []
for d in DOMAINS:
    t = read(f"research/domains/{d}/README.md")
    if not t: bad.append(f"{d}: README missing"); continue
    bad += [f"{d}: missing {s}" for s in DOMAIN_SECTIONS if s not in t]
    owners = set(re.findall(r"^- (R\d{3}) ", t, re.M))
    if not owners: bad.append(f"{d}: no employee documented")
    bad += [f"{d}: unknown employee {e}" for e in set(re.findall(r"\bR\d{3}\b", t)) if e not in agents]
    if d not in deps: bad.append(f"{d}: not in dependency matrix")
    else:
        bad += [f"{d}: depends on unknown domain {x}" for x in deps[d]["depends_on"] if x not in DOMAINS]
        bad += [f"{d}: dependency {x} not named in README" for x in deps[d]["depends_on"] if f"research/domains/{x}/" not in t]
        if set(deps[d]["employees"]) != owners: bad.append(f"{d}: employees differ between README and dependency matrix")
    if "NOT STARTED" not in t: bad.append(f"{d}: not marked NOT STARTED")
have = sorted(os.path.basename(x.rstrip("/")) for x in glob.glob("research/domains/*/"))
bad += [f"unapproved domain {d}" for d in have if d not in DOMAINS]
check("Domains", "31 approved domains, each README documents all eleven required parts; owners and collaborators resolve", bad, f"{len(have)} domains")
orphan = [e for e in expected if e in by and by[e]["home_domains"] != ["organization"] and not any(e in deps.get(d, {}).get("employees", []) for d in DOMAINS)]
check("Domains", "every domain employee is listed by at least one domain", orphan)

# ---------------- Collaboration infrastructure
check("Collaboration", "protocols, workflows, matrices and templates exist", [f"{k}: {ORG + v} missing" for k, v in ORG_DOCS.items() if not os.path.exists(ORG + v)], f"{len(ORG_DOCS)} documents")
proto = read(ORG + "EMPLOYEE_CONSULTATION_PROTOCOL.md")
check("Collaboration", "consultation protocol defines all seventeen fields and supports unanswered, follow-up, multiple-response, disputed and escalated cases",
      [f for f in CFIELDS if f"| {f} |" not in proto] + [w for w in ("UNANSWERED", "FOLLOW-UP", "DISPUTED", "ESCALATED", "Several responders") if w not in proto])
req, rsp = read(ORG + "COLLABORATION_REQUEST_TEMPLATE.md"), read(ORG + "COLLABORATION_RESPONSE_TEMPLATE.md")
check("Collaboration", "request and response templates together carry all seventeen fields", [f for f in CFIELDS if f"**{f}:**" not in req + rsp])
rec = read(ORG + "COLLABORATION_RECORD_TEMPLATE.md")
check("Collaboration", "collaboration record covers assignment, consultation, evidence, accepted and rejected findings, disagreements and independent checks",
      [w for w in ("Employees assigned", "Consultations", "Why consulted", "Evidence provided", "Accepted or rejected", "Disagreements", "Independent checks", "Did not author or contribute") if w not in rec])
cp = read(ORG + "EMPLOYEE_COLLABORATION_PROTOCOL.md")
check("Collaboration", "separation of author, collaborator, source verifier, methodology auditor, independent reviewer and founder is explicit",
      [w for w in ("| Author |", "| Collaborator |", "| Source verifier", "| Methodology auditor", "| Independent reviewer |", "| Founder |") if w not in cp])
check("Collaboration", "native-tool limitation and the future orchestration interface are documented; no private reasoning is recorded",
      [w for w in ("Limitation", "Future orchestration interface", "Private reasoning is not recorded") if w not in cp])
bad = []
for p in glob.glob("research/assignments/**/collaboration/*.md", recursive=True):
    t = read(p)
    bad += [f"{p}: missing field {f}" for f in CFIELDS if f"**{f}:**" not in t]
    for f in ("Requesting employee ID", "Responding employee ID"):
        m = re.search(r"\*\*" + f + r":\*\* (\S+)", t)
        if not m or (m.group(1) not in agents and m.group(1) not in HUMAN_ROLES): bad.append(f"{p}: {f} does not resolve")
    a, b = (re.search(r"\*\*" + f + r":\*\* (\S+)", t) for f in ("Requesting employee ID", "Responding employee ID"))
    if a and b and a.group(1) == b.group(1): bad.append(f"{p}: requester and responder are the same")
check("Collaboration", "every consultation record on file is complete and its employee IDs resolve", bad, f"{len(glob.glob('research/assignments/**/collaboration/*.md', recursive=True))} records")
bad = []
for p in glob.glob("research/assignments/*/ASSIGNMENT.md"):
    t = read(p); g = lambda f: set(re.findall(r"R\d{3}", (re.search(r"\*\*" + f + r"[^:]*:\*\* (.*)", t) or [0, ""])[1]))
    authors = g("Primary specialists")
    for role in ("Source verifier", "Methodology auditor", "Independent reviewer"):
        if g(role) & authors: bad.append(f"{p}: {role} is also an author")
    if "infrastructure-test" in p and "SYNTHETIC INFRASTRUCTURE TEST" not in t: bad.append(f"{p}: synthetic test not labelled")
check("Collaboration", "in every assignment on file, verifier, auditor and reviewer are not authors; synthetic tests are labelled", bad, f"{len(glob.glob('research/assignments/*/ASSIGNMENT.md'))} assignments")

# ---------------- Research infrastructure
bad = []
for t in TEMPLATES:
    s = read(TPL + t + "_TEMPLATE.md")
    if not s: bad.append(f"{t}_TEMPLATE.md missing"); continue
    bad += [f"{t}: missing field {f}" for f in RFIELDS if f"**{f}:**" not in s]
check("Research infrastructure", "twelve research templates exist and each carries the sixteen common fields", bad)
gov = read(ORG + "RESEARCH_GOVERNANCE.md")
kinds = ["Scientific evidence", "Historical fact", "Cultural account", "Oral tradition", "Belief", "Mythology", "Fiction", "Computational hypothesis", "Experimental observation", "Founder decision"]
check("Research infrastructure", "governance distinguishes the ten kinds of statement and defines the ten research-to-product stages",
      [k for k in kinds if f"| {k} |" not in gov] + [f"stage {n}" for n in range(1, 11) if not re.search(rf"^\| {n} \| ", gov, re.M)])
check("Research infrastructure", "queue, dataset register, assignments folder and cross-domain indexes exist",
      [p for p in (ORG + "RESEARCH_QUEUE.md", "research/datasets-register.md", "research/assignments/README.md", "research/literature-notes/README.md", "research/hypotheses/README.md", "research/experiments/README.md") if not os.path.exists(p)])
q = read(ORG + "RESEARCH_QUEUE.md")
check("Research infrastructure", "no research assignment is marked authorized or in progress", [l for l in q.split("\n") if re.search(r"\| (\*\*)?(AUTHORIZED|IN PROGRESS|IN REVIEW)", l)])
bad = [f for f in PROGRAMME if not os.path.exists(PROG + f)]
bad += [f"{f}: not marked NOT STARTED — RESEARCH PENDING" for f in PROGRAMME if os.path.exists(PROG + f) and "NOT STARTED — RESEARCH PENDING" not in read(PROG + f)]
spec = read("docs/specifications/GENERATIONAL_MODEL_INHERITANCE_SPECIFICATION.md")
bad += [] if "NOT STARTED — RESEARCH PENDING" in spec else ["draft specification not marked NOT STARTED"]
check("Research infrastructure", "generational inheritance programme framework exists and is marked NOT STARTED — RESEARCH PENDING", bad)
started = [p for p in glob.glob("research/domains/*/*/") + glob.glob("research/programs/*/*/")]
check("Research infrastructure", "no research content has been filed in any domain or programme", started)

# ---------------- Documentation (delegated to the repository validator)
r = subprocess.run([sys.executable, "tools/validate_repo.py"], capture_output=True, text=True)
last = r.stdout.strip().split("\n")[-1] if r.stdout.strip() else "no output"
check("Documentation", "repository validator: references, requirement IDs, ADRs, acceptance tests, terminology, orphans", [l.strip() for l in r.stdout.split("\n") if l.startswith("FAIL")], last)
readme = read("README.md")
check("Documentation", "top-level areas are indexed in the README", [p for p in ("research/organization/", "research/templates/", "research/assignments/", "research/programs/", "research/domains/", "docs/planning/", "docs/specifications/", "docs/decisions/", ".claude/") if f"`{p}`" not in readme])

# ---------------- Security
try:
    s = json.load(open(".claude/settings.json")); deny = s["permissions"]["deny"]
    bad = [w for w in (".env", "secrets", "/data/", "eval/holdout", "eval/private", "docs/archive") if not any(w in d for d in deny)]
    bad += ["settings grant allow rules; a shared project file should only restrict"] if s["permissions"].get("allow") else []
except Exception as ex:
    bad = [f"settings.json: {ex}"]
check("Security", "settings JSON is valid and protects secrets, private data, held-out evaluation material and the archive", bad)
bad = [f"{e}: has a shell but is not a measurement or validation role" for e, a in agents.items() if "Bash" in a["tools"] and e not in SHELL_ALLOWED]
bad += [f"{e}: can delegate" for e, a in agents.items() if "Agent" in a["tools"] and e != "R001"]
bad += [f"{e}: inherits all tools" for e, a in agents.items() if a["tools"] == [""]]
check("Security", "agent permissions follow least privilege: shell only for five measuring roles, delegation only for R001, no agent inherits all tools", bad)
tracked = [f for f in git("ls-files", "--cached", "--others", "--exclude-standard").split("\n") if f and os.path.exists(f)]
pat = re.compile(r"hf_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|ghp_[A-Za-z0-9]{30,}")
bad = [f for f in tracked if os.path.getsize(f) < 2_000_000 and pat.search(open(f, errors="ignore").read())]
bad += [f for f in tracked if f.lower().endswith((".gguf", ".safetensors", ".onnx", ".bin", ".pt", ".pth", ".ckpt", ".pdf")) or os.path.getsize(f) > 5_000_000]
bad += [f for f in tracked if re.search(r"(^|/)(data|eval/holdout|eval/private|secrets)/", f)]
check("Security", "no secrets, model binaries, papers or protected data are tracked or trackable", bad)
sec = read(".claude/rules/security.md") + gov
check("Security", "rules cover untrusted content, protected data, licences, provenance, retention and deletion", [w for w in ("Untrusted content", "held-out", "Copyright", "Provenance", "Retention", "Deletion") if w not in sec])

# ---------------- Architecture and decisions
INV = "not a third brain"
design = ["CLAUDE.md", "AGENTS.md", "README.md", "docs/ARCHITECTURE_OVERVIEW.md", "docs/DATA_AND_MEMORY_MODEL.md", "docs/SECURITY_AND_SAFETY.md", "docs/specifications/PHASE1_INTERFACE_SPECIFICATION.md",
          "docs/specifications/GENERATIONAL_MODEL_INHERITANCE_SPECIFICATION.md", ORG + "RESEARCH_GOVERNANCE.md", ORG + "EMPLOYEE_COLLABORATION_PROTOCOL.md", PROG + "README.md", ".claude/rules/engineering.md"]
check("Architecture", "two-brain invariant is stated in the design and instruction documents and in every employee definition",
      [p for p in design if INV not in read(p)] + [a["path"] for a in agents.values() if INV not in a["body"]])
log = read("docs/decisions/DECISION_LOG.md")
check("Architecture", "every recorded founder decision is still present in the decision log", [d.strip("| #") for d in DECISIONS if d not in log])
bad = [f"{p}: no longer Approved" for p in glob.glob("docs/decisions/ADR-000[1567]-*.md") if "**Status:** Approved" not in read(p)]
bad += [f"{a} was created although blocked or not yet due" for a in ("ADR-0002", "ADR-0003", "ADR-0004", "ADR-0008") if glob.glob(f"docs/decisions/{a}-*.md")]
at = read("requirements/acceptance-tests/ACCEPTANCE_TESTS.md")
bad += [] if at.count("*(provisional") == 19 else [f"provisional threshold markers: {at.count('*(provisional')}, expected 19"]
bad += [] if not os.path.exists("docs/CPU_BASELINE_REPORT.md") else ["a CPU baseline report exists although the benchmark evidence is not complete and reviewed"]
bad += [] if "RO-13 remains the tooling decision in force" in log else ["tooling decision RO-13 not preserved"]
check("Architecture", "no approved decision is silently reversed: ADRs approved, blocked ADRs absent, thresholds provisional, no premature baseline report", bad)
check("Architecture", "both instruction files exist and CLAUDE.md imports AGENTS.md", ([] if re.search(r"^@AGENTS\.md$", read("CLAUDE.md"), re.M) else ["no import"]) + [p for p in ("CLAUDE.md", "AGENTS.md") if not os.path.exists(p)])

total = sum(len(v) for v in groups.values()); failed = sum(1 for v in groups.values() for _, p in v if p)
print()
for g, v in groups.items():
    print(f"{g}: {sum(1 for _, p in v if not p)} of {len(v)} passed")
print(f"\n{total - failed} of {total} readiness checks passed" + (f"; FAILED: {failed}" if failed else ""))
sys.exit(1 if failed else 0)
