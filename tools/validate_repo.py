#!/usr/bin/env python3
"""Repository consistency checks for the Artificial Human AI Platform.

Run from the repository root:  python3 tools/validate_repo.py
Exit status 0 only if every check passes. Standard library only.
"""
import glob, hashlib, json, os, re, subprocess, sys

MASTER = "docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md"
RTM = "docs/REQUIREMENTS_TRACEABILITY.md"
AT = "requirements/acceptance-tests/ACCEPTANCE_TESTS.md"
REVIEW = "docs/reviews/PHASE0_ARCHITECT_REVIEW.md"
REGISTRY = "research/organization/AGENT_REGISTRY.md"
TERMS = "docs/specifications/TERM_REGISTRY.md"
PHASE1 = "docs/specifications/PHASE1_INTERFACE_SPECIFICATION.md"
ID = r"\b[A-Z][A-Z-]*-\d{3}\b"
# Documents that are deliberately not written yet (docs/decisions/DECISION_LOG.md, founder approval of 2026-11-30).
PENDING = {"CPU_BASELINE_REPORT.md", "ADR-0002-shared-brain-model-and-runtime.md", "models_manifest.json"}   # the manifest is copied into results when the main benchmark pass ends
PENDING_PATHS = {"docs/CPU_BASELINE_REPORT.md", "docs/decisions/ADR-0002-shared-brain-model-and-runtime.md", "benchmarks/results/models_manifest.json"}
ADR_NOT_DUE = {"ADR-0002", "ADR-0003", "ADR-0004", "ADR-0008"}
DOMAINS = ("neuroscience cognitive-science psychology biology human-development language literacy mathematics physics "
           "chemistry geography earth-sciences history archaeology anthropology tamil-culture world-cultures philosophy "
           "religion mythology literature storytelling arts music sociology economics politics law computer-science "
           "engineering professional-knowledge").split()
DOMAIN_SUBDIRS = {"primary-sources", "notes", "verified-evidence", "conflicting-findings", "hypotheses", "synthesis", "files", "downloads"}
DOMAIN_HEADINGS = ["## Scope", "## Research questions", "## Evidence requirements", "## Relationship to the product", "## Research employees"]
TOOLS = {"Read", "Grep", "Glob", "Bash", "Edit", "Write", "WebFetch", "WebSearch", "Agent", "Skill", "TodoWrite", "NotebookEdit"}
AGENT_FIELDS = {"name", "description", "tools", "model"}   # only fields Claude Code documents; custom metadata goes in the body
COHORT = {"R001", "R002", "R003", "R004", "R011", "R034", "R060", "R088"}
HISTORICAL = re.compile(r"superseded|formerly|historical|earlier wording|C-08|U-1\b|twice says|three-brain terminology|Does \"three-brain\"", re.I)
SECRET = re.compile(r"hf_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|ghp_[A-Za-z0-9]{30,}")

results = []
def check(name, problems, detail=""):
    problems = list(problems)
    results.append((name, problems))
    print(("PASS" if not problems else "FAIL") + f"  {name}" + (f"  [{detail}]" if detail else ""))
    for p in problems[:15]:
        print(f"        - {p}")
    if len(problems) > 15:
        print(f"        ... and {len(problems) - 15} more")

def read(p):
    return open(p, encoding="utf-8").read()

def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout

files = [f for f in git("ls-files", "--cached", "--others", "--exclude-standard").split("\n") if f and os.path.exists(f)]
md = [f for f in files if f.endswith(".md")]
current_md = [f for f in md if not f.startswith("docs/archive/")]
names = {}
for f in files:
    names.setdefault(os.path.basename(f), []).append(f)

# ---- 1-3. requirement IDs and traceability rows
master = read(MASTER)
master_ids = sorted({i for i in re.findall(ID, master) if not i.startswith(("AHAP-", "FD-"))})
rows = re.findall(r"^\| ([A-Z][A-Z-]*-\d{3}) ", read(RTM), re.M)
count = {r: rows.count(r) for r in set(rows)}
check("every master requirement ID has exactly one traceability row",
      [f"{i}: {count.get(i, 0)} rows" for i in master_ids if count.get(i, 0) != 1], f"{len(master_ids)} master IDs")
fdr = sorted(r for r in set(rows) if r.startswith("FDR-"))
check("every founder-decision requirement has exactly one traceability row, numbered without gaps",
      [f"{i}: {count[i]} rows" for i in fdr if count[i] != 1] + ([] if fdr == [f"FDR-{n:03d}" for n in range(1, len(fdr) + 1)] else ["FDR numbering has gaps"]),
      f"{len(fdr)} FDR IDs")
check("no duplicate or unknown rows in the traceability matrix",
      [f"{i} appears {c} times" for i, c in count.items() if c > 1] + [f"{i} is neither a master ID nor FDR" for i in set(rows) if i not in master_ids and not i.startswith("FDR-")])
known_ids = set(master_ids) | set(fdr)

# ---- 4. acceptance tests
at_defs = re.findall(r"^\| (AT-[A-Z]+-\d{2}) ", read(AT), re.M)
at_used = {}
for f in current_md:
    for t in re.findall(r"\bAT-[A-Z]+-\d{2}\b", read(f)):
        at_used.setdefault(t, f)
AT_EXPECTED = 131   # raise deliberately when tests are added
check("all acceptance-test references resolve; no duplicate test IDs",
      [f"{t} (used in {f}) is not defined" for t, f in sorted(at_used.items()) if t not in at_defs] + [f"{t} defined twice" for t in set(at_defs) if at_defs.count(t) > 1],
      f"{len(set(at_defs))} tests defined")
check("acceptance-test count is the recorded baseline", [] if len(set(at_defs)) == AT_EXPECTED else [f"{len(set(at_defs))} tests, recorded baseline {AT_EXPECTED}"])

# ---- 5. issue codes
issue_defs = set(re.findall(r"^(?:### |\| )([CUG]-\d{2})", read(REVIEW), re.M))
bad = []
for f in current_md:
    for c in set(re.findall(r"\b[CUG]-\d{2}\b", read(f))):
        if c not in issue_defs:
            bad.append(f"{c} in {f}")
check("all issue references (C-, U-, G-) resolve", bad, f"{len(issue_defs)} issues defined")

# ---- 6. ADRs
adr_files = {re.match(r"(ADR-\d{4})", os.path.basename(f)).group(1): f for f in files if re.match(r"ADR-\d{4}", os.path.basename(f))}
bad = []
for f in current_md:
    for a in set(re.findall(r"\bADR-\d{4}\b", read(f))):
        if a not in adr_files and a not in ADR_NOT_DUE:
            bad.append(f"{a} in {f} has no file and is not on the not-yet-due list")
bad += [f"{a} exists but is blocked or not yet due" for a in ADR_NOT_DUE if a in adr_files]
check("all ADR references resolve; no blocked ADR has been created", bad, f"{len(adr_files)} ADR files; not yet due: {', '.join(sorted(ADR_NOT_DUE))}")

# ---- 7. file references and Markdown links
def resolves(ref, src):
    ref = ref.split("#")[0]
    if not ref or any(c in ref for c in "*<>{}") or "NNNN" in ref or ref.startswith(("http", "~", "/")):   # NNNN marks a template placeholder
        return True
    base = os.path.basename(ref)
    if base in PENDING:
        return ref in PENDING_PATHS
    if os.path.exists(os.path.join(os.path.dirname(src), ref)) or os.path.exists(ref):
        return True
    return False          # bare file names are not accepted: references are paths from the repository root
bad = []
for f in current_md + [x for x in files if x.endswith(".py")]:
    if f == MASTER:
        continue          # the master's section 28.1 lists a recommended future structure
    text = re.sub(r"```.*?```", "", read(f), flags=re.S)
    refs = re.findall(r"`([\w./-]+\.(?:md|py|json))`", text) + re.findall(r"\]\(([^)\s]+)\)", text)
    bad += [f"{r} in {f}" for r in sorted(set(refs)) if not resolves(r, f)]
check("all documentation paths and relative Markdown links resolve from the repository root", bad, f"pending by decision: {', '.join(sorted(PENDING))}")

# ---- 8. terminology
bad = []
for f in current_md + [x for x in files if x.endswith((".py", ".json"))]:
    for n, line in enumerate(read(f).split("\n"), 1):
        if "three-brain" in line.lower() and not HISTORICAL.search(line) and f != "tools/validate_repo.py":
            bad.append(f"{f}:{n}")
check("no three-brain terminology outside the archive and labelled historical references", bad)
check("canonical ADR-0001 file is the two-brain one", [] if os.path.exists("docs/decisions/ADR-0001-two-brain-boundaries.md") and not glob.glob("docs/decisions/*three-brain*") else ["ADR-0001 file name"])

# ---- 9. master and archive untouched
head_master = subprocess.run(["git", "show", f"HEAD:{MASTER}"], capture_output=True).stdout
check("master requirements are byte-identical to the last commit and are version 0.3",
      ([] if hashlib.sha256(head_master).hexdigest() == hashlib.sha256(open(MASTER, "rb").read()).hexdigest() else ["differs from HEAD"])
      + ([] if "**Version:** 0.3" in master else ["version line is not 0.3"]))
arch = read("docs/archive/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS_v0.1.md")
check("archived v0.1 master is version 0.1 and names the current ADR-0001 file (founder decision RO-14)",
      ([] if "**Version:** 0.1" in arch else ["version line"]) + ([] if "ADR-0001-two-brain-boundaries.md" in arch else ["ADR file-name line"]))

# ---- 10. agents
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
agents, bad = [], []
SECTIONS = ["## Mission", "## Responsibilities", "## Research methodology", "## Evidence and citation requirements", "## Expected deliverables",
            "## Tool permissions", "## Reporting and collaboration", "## Evaluation criteria", "## Escalation conditions"]
for p in sorted(glob.glob(".claude/agents/**/*.md", recursive=True)):
    fm, body = frontmatter(p)
    if fm is None:
        bad.append(f"{p}: frontmatter does not parse"); continue
    for k in ("name", "description", "tools"):
        if not fm.get(k):
            bad.append(f"{p}: missing {k}")
    bad += [f"{p}: unsupported frontmatter field {k}" for k in fm if k not in AGENT_FIELDS]
    def cell(label):          # employee ID, division and status live in the body table, not in frontmatter
        m = re.search(r"^\| " + label + r" \| (.+?) \|$", body, re.M)
        return m.group(1) if m else ""
    name, eid = fm.get("name", ""), cell("Employee ID")
    if not re.fullmatch(r"R\d{3}", eid) or not cell("Division"):
        bad.append(f"{p}: body lacks employee ID or division")
    if ":" in name or name.startswith("-") or len(name) > 256 or not name.startswith(eid.lower() + "-"):
        bad.append(f"{p}: invalid name {name!r}")
    if os.path.basename(p) != name + ".md":
        bad.append(f"{p}: file name does not match agent name")
    bad += [f"{p}: unknown tool {t}" for t in map(str.strip, fm.get("tools", "").split(",")) if t not in TOOLS]
    bad += [f"{p}: missing section {s}" for s in SECTIONS if s not in body]
    want = "INITIAL COHORT" if eid in COHORT else "DEFINED — NOT IN INITIAL COHORT"
    if cell("Status") != want:
        bad.append(f"{p}: status {cell('Status')!r}, expected {want!r}")
    bad += [f"{p}: cites unknown requirement {i}" for i in set(re.findall(ID, body)) if i not in known_ids and not i.startswith(("ATS-", "AHAP-"))]
    agents.append((eid, name, fm.get("description", ""), p))
ids = [a[0] for a in agents]
bad += [f"employee ID {i} is missing or duplicated" for i in (f"R{n:03d}" for n in range(1, 101)) if ids.count(i) != 1]
bad += [f"duplicate agent name {n}" for n in {a[1] for a in agents} if [a[1] for a in agents].count(n) > 1]
desc_chars = sum(len(a[2]) for a in agents)
if desc_chars / 3 > 15000:
    bad.append(f"combined descriptions about {desc_chars // 3} tokens, over the 15,000 warning level")
bad += [f"{a[3]}: description longer than 300 characters" for a in agents if len(a[2]) > 300]
bad += [] if len(agents) == 100 else [f"{len(agents)} definition files, expected exactly 100"]
check("100 unique research-employee definitions with valid frontmatter, names, descriptions, tools and required sections", bad,
      f"{len(agents)} files; combined descriptions {desc_chars} characters, at most about {desc_chars // 3} tokens")
reg = read(REGISTRY)
reg_rows = dict(re.findall(r"^\| (R\d{3}) \|.*`(\.claude/agents/[^`]+)` \|$", reg, re.M))
check("agent registry agrees with the definition files",
      [f"{e}: registry says {reg_rows.get(e)}, file is {p}" for e, _, _, p in agents if reg_rows.get(e) != p] + ([] if len(reg_rows) == 100 else [f"registry lists {len(reg_rows)} employees"]))

# ---- 11. skills, rules, settings
bad = []
for d in sorted(glob.glob(".claude/skills/*/")):
    p = d + "SKILL.md"
    if not os.path.exists(p):
        bad.append(f"{d}: no SKILL.md"); continue
    fm, body = frontmatter(p)
    if fm is None or not fm.get("description") or fm.get("name") != os.path.basename(d.rstrip("/")) or len(fm["description"]) > 1536 or not body.strip():
        bad.append(f"{p}: invalid frontmatter, name, description or empty body")
rules = sorted(glob.glob(".claude/rules/**/*.md", recursive=True))
bad += [f"{r}: empty" for r in rules if len(read(r).strip()) < 100]
if not rules or not glob.glob(".claude/skills/*/SKILL.md"):
    bad.append("no rules or no skills found")
bad += [] if len(rules) == 4 and len(glob.glob(".claude/skills/*/SKILL.md")) == 4 else ["expected exactly four rules files and four skills"]
check("skills and project rules are well formed", bad, f"{len(glob.glob('.claude/skills/*/SKILL.md'))} skills, {len(rules)} rules")
try:
    s = json.load(open(".claude/settings.json"))
    deny = s["permissions"]["deny"]
    bad = [f"malformed rule {r!r}" for r in deny if not re.match(r"^(Read|Edit|Write|Bash|WebFetch)\(.+\)$", r)]
    bad += [f"settings.json contains {k}, which a shared project file should not set" for k in ("env", "apiKeyHelper") if k in s]
    bad += ["no deny rule protects secrets"] if not any(".env" in r for r in deny) else []
    bad += ["no deny rule protects held-out evaluation items"] if not any("eval/holdout" in r for r in deny) else []
except Exception as e:
    bad = [f"settings.json: {e}"]
check("project settings are valid JSON with the expected deny rules", bad)
cl = read("CLAUDE.md")
check("CLAUDE.md is concise, states the two-brain invariant, and the engineering rules are in .claude/rules/",
      ([] if cl.count("\n") < 200 else ["over 200 lines"]) + ([] if "not a third brain" in cl else ["two-brain invariant missing"])
      + ([] if os.path.exists(".claude/rules/engineering.md") else ["engineering rules missing"])
      + ([] if all(os.path.exists(x[1:]) for x in re.findall(r"^@\S+", cl, re.M)) else ["an @import points to a missing file"]))

# ---- 12. research domains
bad = []
have = sorted(os.path.basename(d.rstrip("/")) for d in glob.glob("research/domains/*/"))
bad += [f"missing domain {d}" for d in DOMAINS if d not in have] + [f"unapproved domain {d}" for d in have if d not in DOMAINS]
for d in have:
    p = f"research/domains/{d}/README.md"
    if not os.path.exists(p):
        bad.append(f"{p} missing"); continue
    t = read(p)
    bad += [f"{p}: missing heading {h}" for h in DOMAIN_HEADINGS if h not in t]
    if len(t) < 600:
        bad.append(f"{p}: too short to be meaningful")
    bad += [f"{p}: cites unknown requirement {i}" for i in set(re.findall(ID, t)) if i not in known_ids and not i.startswith("ATS-")]
    bad += [f"research/domains/{d}/{s}: not a permitted subfolder" for s in os.listdir(f"research/domains/{d}") if os.path.isdir(f"research/domains/{d}/{s}") and s not in DOMAIN_SUBDIRS]
texts = [read(f"research/domains/{d}/README.md") for d in have if os.path.exists(f"research/domains/{d}/README.md")]
if len(set(texts)) != len(texts):
    bad.append("two domain READMEs are identical")
bad += [f"{p} missing" for p in ("research/literature-notes/README.md", "research/hypotheses/README.md", "research/experiments/README.md", "research/datasets-register.md", "research/domains/README.md") if not os.path.exists(p)]
check("31 approved research domains, each with an individual README and only permitted subfolders; top-level research structure present", bad, f"{len(have)} domains")
bad = []
for p in glob.glob("research/**/*", recursive=True):
    if os.path.isfile(p) and p.lower().endswith((".pdf", ".epub", ".djvu", ".zip")) and p in files:
        bad.append(f"{p} would be committed")
check("no research papers or bulk downloads are trackable", bad)

# ---- 13. term registry and Phase 1 specification
t = read(TERMS)
term_rows = [r for r in re.findall(r"^\| (.+?) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \|$", t, re.M) if r[0] not in ("Term", "---")]
bad = [f"term {r[0]!r} cites undefined test {x}" for r in term_rows for x in re.findall(r"AT-[A-Z]+-\d{2}", r[3]) if x not in at_defs]
bad += [f"term {r[0]!r} has no test" for r in term_rows if not re.search(r"AT-[A-Z]+-\d{2}", r[3])]
bad += [f"term {r[0]!r} has no disclaimer" for r in term_rows if len(r[4].strip()) < 3]
bad += ["fewer than 20 terms"] if len(term_rows) < 20 else []
check("terminology registry: every term has a definition, an existing test and a disclaimer", bad, f"{len(term_rows)} terms")
p1 = read(PHASE1)
bad = [f"unknown requirement {i}" for i in sorted(set(re.findall(ID, p1))) if i not in known_ids and not i.startswith(("ATS-", "AHAP-", "FD-", "IF-"))]
bad += [f"undefined test {x}" for x in sorted(set(re.findall(r"AT-[A-Z]+-\d{2}", p1))) if x not in at_defs]
bad += [f"missing contract {c}" for c in ("IF-CLOCK", "IF-LEDGER", "IF-CHECKPOINT", "IF-STOP", "IF-QUOTA", "IF-AUDIT", "IF-ARM", "IF-SIGNALS") if c not in p1]
check("Phase 1 interface specification: eight contracts present; all requirement and test references resolve", bad)

# ---- 14. safety coverage
rtm = read(RTM)
bad = []
for i in master_ids:
    if i.split("-")[0] in ("SAFE", "IAM", "AUT") or i in ("INV-007", "INV-010", "NFR-004", "NFR-013", "DATA-006"):
        m = re.search(r"^\| " + re.escape(i) + r" \|(.*)$", rtm, re.M)
        if not m or not re.search(r"AT-[A-Z]+-\d{2}", m.group(1)):
            bad.append(f"{i} has no acceptance test in its traceability row")
for f in (AT, "docs/SECURITY_AND_SAFETY.md"):
    bad += [f"{f}: hard invariant H-{n} missing" for n in range(1, 8) if f"| H-{n} |" not in read(f)]
check("privacy, security and safety requirements each have an acceptance test; hard invariants H-1 to H-7 present", bad)
check("provisional thresholds are still marked provisional", [] if read(AT).count("*(provisional") >= 19 and "*(proposed" not in read(AT) else ["threshold markers changed"],
      f"{read(AT).count('*(provisional')} markers")

# ---- 15. orphans, secrets, benchmark evidence
bad = []
alltext = {f: read(f) for f in md + [x for x in files if x.endswith(".py")]}
for f in current_md:
    b = os.path.basename(f)
    if b in ("README.md", "SKILL.md", "CLAUDE.md") or f.startswith((".claude/agents/", ".claude/rules/")):
        continue
    if not any(b in t for g, t in alltext.items() if g != f):
        bad.append(f"{f} is referenced by no other file")
check("no orphaned documents", bad)
bad = [f for f in files if not f.startswith("benchmarks/.work") and os.path.getsize(f) < 2_000_000 and SECRET.search(open(f, errors="ignore").read())]
bad += [f"tracked but ignored: {f}" for f in git("ls-files", "-ci", "--exclude-standard").split("\n") if f]
bad += [f"sensitive-looking tracked file: {f}" for f in git("ls-files").split("\n") if re.search(r"(^|/)\.env($|\.)|\.pem$|\.key$|credential|secret", f, re.I) and not f.endswith(".example")]
check("no secrets in tracked or trackable files", bad)
check("no model binaries or other large files are tracked", [f for f in git("ls-files").split("\n") if f and (f.lower().endswith((".gguf", ".safetensors", ".onnx", ".bin", ".pt", ".pth", ".ckpt")) or os.path.getsize(f) > 5_000_000)])
check("benchmark harness and raw results are in place", [p for p in ("benchmarks/cpu_baseline.py", "benchmarks/results") if not os.path.exists(p)],
      f"{len(glob.glob('benchmarks/results/*.json'))} raw result files")

failed = [n for n, p in results if p]
print(f"\n{len(results) - len(failed)} of {len(results)} checks passed" + (f"; FAILED: {len(failed)}" if failed else ""))
sys.exit(1 if failed else 0)
