#!/usr/bin/env python3
"""kit.py — utility for the governance kit (Python 3.9+, stdlib only).

Commands
  lint                        IDs, depends, clause references (DOC§n.n), budgets, expired facts (warn)
  index                       regenerate governance/INDEX.md (deterministic, CI-checkable)
  pack                        build a load-set (L7§2) as one Markdown file, with its stamp
  checksum <file>             SHA-256 of a manifest, ignoring its checksum:/approvals: lines
  facts [--strict]            list expired / soon-expiring facts (L6§5); --strict exits 1 if any expired
  new-project                 scaffold /projects/<CODE>/ from the domain's profile template + registry row
  new-brief                   create the next numbered BRIEF for a project + registry row (RS-CORE-01)
  prcheck --base <ref>        change control for pull requests (L1): versions bumped, CHANGELOG updated

Examples
  python3 tools/kit.py lint
  python3 tools/kit.py new-project --domain PS --code PS-MAIN --name "Main stock portfolio"
  python3 tools/kit.py new-brief --project PS-MAIN --ruleset RS-PS-07 --title "Metadata batch 01"
  python3 tools/kit.py pack --type execution --ruleset RS-PS-07 \
      --profile projects/PS-MAIN/profile.md --brief projects/PS-MAIN/briefs/PS-MAIN-T-0001__metadata-batch-01__r1.md -o pack.md
  python3 tools/kit.py pack --type execution --ruleset RS-CORE-03 --also RS-WP-05 --brief b.md --output out.md -o a1.md
  python3 tools/kit.py pack --type audit-a2 --ruleset RS-WP-05 --brief b.md --output out.md -o a2.md
  python3 tools/kit.py prcheck --base origin/main
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GOV = ROOT / "governance"
REG = ROOT / "registers"
PROJ = ROOT / "projects"
SCAN = ["governance", "registers", "bootstrap", "runtime", "projects", ".claude", "README.md", "CLAUDE.md"]

BUDGETS = {  # K§12.2, bytes
    "kernel": 15_000, "domain-constitution": 10_000, "law": 7_000,
    "domain-law": 7_000, "protocol": 6_000, "ruleset": 4_500,
}
GOVERNED = set(BUDGETS)
ORDER = ["kernel", "domain-constitution", "law", "domain-law", "protocol", "ruleset",
         "profile-template", "register"]
PROTOCOL_FOR = {
    "orchestrator": "P-ORCH", "execution": "P-EXEC", "research": "P-RES",
    "working": "P-WORK", "arbitration": "P-ARB", "operator": "P-OPS", "audit-a2": None,
}
CORE_LAWS = [f"L{i}" for i in range(1, 8)]
DOMAINS = ("PS", "WP", "SH")
PROJECT_DIRS = ["briefs", "outputs", "audits", "research", "manifests", "runs", "snapshots"]
AUDIT_PLAN = {  # L4§2.1 minimums
    "R0": "self-check",
    "R1": "self-check + A1 (A2: first task per rule-set version, then 1 in 10 — L4§2.1)",
    "R2": "self-check + A1 + A2 (first 3 per rule-set version / new project, then 1 in 5 — L4§2.1)",
    "R3": "self-check + A1 + A2 + Principal approval",
}

DOC_ID = r"(?:K|DC-[A-Z]{2}|L\d|DL-[A-Z]{2}-\d|RS-[A-Z]{2,4}-\d{2}|P-[A-Z]{3,4})"
REF_RE = re.compile(r"(?<![\w-])(" + DOC_ID + r")§(\d+(?:\.\d+)*)")
BARE_RE = re.compile(r"(?<![\w-])(DC-[A-Z]{2}|DL-[A-Z]{2}-\d|RS-[A-Z]{2,4}-\d{2}|P-[A-Z]{3,4})(?![\w-])")
ANCHOR_RE = re.compile(r"^\s*(?:#{1,6}\s+|[-*]\s+)?(?:\*\*)?§(\d+(?:\.\d+)*)", re.M)
PLACEHOLDERS = {"DC-XX", "DC-YY"}
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")


# ---------------------------------------------------------------- model
class Doc:
    def __init__(self, path: Path, text: str | None = None):
        self.path = path
        self.text = text if text is not None else path.read_text(encoding="utf-8")
        self.meta: dict = {}
        self.body = self.text
        if self.text.startswith("---\n"):
            end = self.text.find("\n---", 4)
            if end != -1:
                for line in self.text[4:end].splitlines():
                    if ":" in line:
                        k, v = line.split(":", 1)
                        v = v.strip()
                        if v.startswith("[") and v.endswith("]"):
                            v = [x.strip() for x in v[1:-1].split(",") if x.strip()]
                        self.meta[k.strip()] = v
                self.body = self.text[end + 4:].lstrip("\n")
        self.anchors = set(ANCHOR_RE.findall(self.body))

    id = property(lambda s: s.meta.get("id"))
    level = property(lambda s: s.meta.get("level", ""))
    version = property(lambda s: s.meta.get("version", "?"))
    size = property(lambda s: len(s.text.encode("utf-8")))

    @property
    def depends(self):
        d = self.meta.get("depends", [])
        return d if isinstance(d, list) else [d]

    def section(self, title_word: str) -> str:
        m = re.search(rf"^## §\d+ [^\n]*{title_word}[^\n]*$(.*?)(?=^## §|\Z)", self.body, re.S | re.M | re.I)
        return m.group(1).strip() if m else ""


DUPES: list = []


def load_docs() -> dict[str, Doc]:
    docs: dict[str, Doc] = {}
    DUPES.clear()
    for base in (GOV, REG):
        for p in sorted(base.rglob("*.md")):
            if "archive" in p.parts:
                continue
            d = Doc(p)
            if not d.id:
                continue
            if d.id in docs:
                DUPES.append((d.id, p, docs[d.id].path))
            docs[d.id] = d
    return docs


def rel(p: Path) -> str:
    return str(p.resolve().relative_to(ROOT))


def scan_files():
    for item in SCAN:
        p = ROOT / item
        if p.is_file():
            yield p
        elif p.is_dir():
            yield from sorted(p.rglob("*.md"))


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60] or "task"


# ---------------------------------------------------------------- markdown tables
def find_table(lines: list[str], header_prefix: str):
    for i, l in enumerate(lines):
        if l.startswith(header_prefix):
            hdr = [c.strip() for c in l.strip().strip("|").split("|")]
            j, rows = i + 2, []
            while j < len(lines) and lines[j].startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            return hdr, rows, i, j
    return None


def append_row(path: Path, header_prefix: str, cells: list[str]) -> None:
    lines = path.read_text(encoding="utf-8").splitlines()
    t = find_table(lines, header_prefix)
    if not t:
        sys.exit(f"table starting with '{header_prefix}' not found in {rel(path)}")
    lines.insert(t[3], "| " + " | ".join(cells) + " |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- facts
def facts_status(today: dt.date | None = None):
    today = today or dt.date.today()
    p = REG / "FACTS.md"
    t = find_table(p.read_text(encoding="utf-8").splitlines(), "| F-ID") if p.exists() else None
    expired, soon = [], []
    if not t:
        return expired, soon
    hdr, rows = t[0], t[1]
    try:
        ie, istat = hdr.index("Expires"), hdr.index("Status")
    except ValueError:
        return expired, soon
    for r in rows:
        if len(r) <= max(ie, istat) or r[istat].upper() in ("SUPERSEDED",):
            continue
        try:
            exp = dt.date.fromisoformat(r[ie])
        except ValueError:
            continue
        if exp < today:
            expired.append((r[0], r[1], r[ie]))
        elif (exp - today).days <= 14:
            soon.append((r[0], r[1], r[ie]))
    return expired, soon


def cmd_facts(args) -> int:
    expired, soon = facts_status()
    print(f"Facts: {len(expired)} expired, {len(soon)} expiring within 14 days")
    for f in expired:
        print("  EXPIRED ", " | ".join(f))
    for f in soon:
        print("  soon    ", " | ".join(f))
    if expired:
        print("Expired facts cannot support R2/R3 work (L6§5.3). Brief a Deep Research refresh.")
    return 1 if (args.strict and expired) else 0


# ---------------------------------------------------------------- lint
def lint_errors(docs: dict[str, Doc]):
    errors, warns = [], []
    for did, p1, p2 in DUPES:
        errors.append(f"duplicate id {did}: {rel(p1)} and {rel(p2)}")
    for d in docs.values():
        if d.level in GOVERNED:
            for f in ("id", "title", "version", "level", "domain", "status", "purpose"):
                if f not in d.meta:
                    errors.append(f"{rel(d.path)}: missing front-matter field '{f}'")
            if not SEMVER.match(d.version):
                errors.append(f"{rel(d.path)}: version '{d.version}' is not MAJOR.MINOR.PATCH")
            budget = BUDGETS[d.level]
            if d.size > budget:
                errors.append(f"{d.id}: {d.size} B exceeds {d.level} budget {budget} B (K§12.2)")
            elif d.size > 0.9 * budget:
                warns.append(f"{d.id}: {d.size} B is within 10% of budget {budget} B")
            if not d.anchors:
                errors.append(f"{d.id}: no clause anchors (§n) found")
        for dep in d.depends:
            if dep not in docs:
                errors.append(f"{d.id}: depends on unknown document '{dep}'")
    for p in scan_files():
        text = p.read_text(encoding="utf-8")
        for m in REF_RE.finditer(text):
            did, clause = m.group(1), m.group(2)
            if did not in docs:
                errors.append(f"{rel(p)}: reference {did}§{clause} → unknown document")
            elif clause not in docs[did].anchors:
                errors.append(f"{rel(p)}: reference {did}§{clause} → no such clause in {did}")
        for m in BARE_RE.finditer(text):
            if m.group(1) not in PLACEHOLDERS and m.group(1) not in docs:
                errors.append(f"{rel(p)}: reference {m.group(1)} → unknown document")
    k = docs.get("K")
    for d in docs.values():
        if d.level == "domain-constitution" and k and k.size + d.size > 25_000:
            warns.append(f"K + {d.id} = {k.size + d.size} B exceeds 25 KB target")
    expired, soon = facts_status()
    warns += [f"fact {f[0]} expired {f[2]}" for f in expired]
    warns += [f"fact {f[0]} expires {f[2]}" for f in soon]
    return errors, warns


def cmd_lint(_args) -> int:
    docs = load_docs()
    errors, warns = lint_errors(docs)
    gov = [d for d in docs.values() if d.level in GOVERNED]
    print(f"Documents: {len(gov)} governed, {len(docs) - len(gov)} other  |  "
          f"errors: {len(errors)}  warnings: {len(warns)}")
    for e in errors:
        print("  ERROR  ", e)
    for w in warns:
        print("  warn   ", w)
    return 1 if errors else 0


# ---------------------------------------------------------------- index
def cmd_index(_args) -> int:
    docs = load_docs()
    lines = ["# INDEX — governance set", "",
             "_Generated by `python3 tools/kit.py index` — do not edit by hand; CI fails if stale. "
             "Orchestrators load this instead of every rule set (L7§2.3)._", ""]
    total = 0
    for lvl in ORDER:
        group = sorted((d for d in docs.values() if d.level == lvl), key=lambda d: d.id)
        if not group:
            continue
        lines += [f"## {lvl}", "", "| ID | Title | Ver | Status | Depends | KB | Purpose |",
                  "|---|---|---|---|---|---|---|"]
        for d in group:
            total += d.size if lvl in GOVERNED else 0
            # registers are live data: their size changes with every entry, so it is not indexed
            kb = "—" if lvl == "register" else f"{d.size/1000:.1f}"
            lines.append(f"| {d.id} | {d.meta.get('title','')} | {d.version} | "
                         f"{d.meta.get('status','')} | {', '.join(d.depends)} | "
                         f"{kb} | {d.meta.get('purpose','')} |")
        lines.append("")
    lines.append(f"Total governed text: {total/1000:.1f} KB")
    (GOV / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote governance/INDEX.md ({total/1000:.1f} KB governed text indexed)")
    return 0


# ---------------------------------------------------------------- load-sets
def loadset(docs, typ, ruleset=None, domain=None, also=()):
    order: list[str] = []

    def add(i: str, recursive: bool = False):
        if i not in docs:
            sys.exit(f"unknown document {i}")
        if i in order:
            return
        order.append(i)
        if recursive:
            for dep in docs[i].depends:
                add(dep, True)

    rs = docs.get(ruleset) if ruleset else None
    if ruleset and not rs:
        sys.exit(f"unknown rule set {ruleset}")
    if not domain and rs and rs.meta.get("domain") in DOMAINS:
        domain = rs.meta["domain"]
    for extra in also:
        d = docs.get(extra)
        if d and not domain and d.meta.get("domain") in DOMAINS:
            domain = d.meta["domain"]
    add("K")
    if domain:
        add(f"DC-{domain}")
    if PROTOCOL_FOR[typ]:
        add(PROTOCOL_FOR[typ])
    if typ == "orchestrator":
        for law in CORE_LAWS:
            add(law)
        if domain:
            for i in sorted(docs):
                if i.startswith(f"DL-{domain}-"):
                    add(i)
    elif typ == "research":
        add("L2"); add("L3"); add("L6")   # L7§2.4 (AM-0008)
    elif typ == "arbitration":
        add("L1"); add("L2")
    elif typ == "operator":
        add("L5"); add("RS-CORE-08")
    elif typ == "execution":
        add("RS-CORE-02", True)
    elif typ == "audit-a2":
        add("L4")
    if rs:
        add(rs.id, True)
    for extra in also:
        add(extra, True)
    rank = {lvl: n for n, lvl in enumerate(ORDER)}
    order = ["K"] + sorted([i for i in order if i != "K"], key=lambda i: (rank.get(docs[i].level, 99), i))
    return order, domain


def stamp_of(docs, order):
    return " ".join(f"{i}@{docs[i].version}" for i in order)


def code_block_in_section(doc: Doc, section: str) -> str:
    m = re.search(rf"^## §{section}\b.*?$(.*?)(?=^## §|\Z)", doc.body, re.S | re.M)
    b = re.search(r"```\n?(.*?)```", m.group(1), re.S) if m else None
    return b.group(1).strip() if b else ""


def ratified_amendments() -> str:
    p = REG / "AMENDMENTS_PENDING.md"
    if not p.exists():
        return "_No amendments register found._"
    lines = p.read_text(encoding="utf-8").splitlines()
    t = find_table(lines, "| AM")
    if not t:
        return "_No amendments table found._"
    hdr, rows = t[0], t[1]
    rat = [r for r in rows if r and r[-1].upper() == "RATIFIED"]
    if not rat:
        return "_No ratified pending amendments._"
    out = ["| " + " | ".join(hdr) + " |", "|" + "---|" * len(hdr)]
    out += ["| " + " | ".join(r) + " |" for r in rat]
    return "\n".join(out)


def cmd_pack(args) -> int:
    docs = load_docs()
    order, _ = loadset(docs, args.type, args.ruleset, args.domain, args.also or [])
    stamp = stamp_of(docs, order)
    parts: list[str] = []
    files = [(lbl, Path(p)) for lbl, p in (("PROFILE", args.profile), ("BRIEF", args.brief),
                                          ("OUTPUT", args.output)) if p]
    if args.type == "audit-a2":
        parts.append("# A2 EXTERNAL AUDIT PACKET\n\n## Instructions\n\n" +
                     code_block_in_section(docs["RS-CORE-04"], "4"))
        if args.note:
            parts.append("## Project-specific instructions\n\n" + Path(args.note).read_text(encoding="utf-8"))
    else:
        parts.append(f"# LOAD-SET — {args.type}" + (f" — {args.ruleset}" if args.ruleset else ""))
    parts.append(f"stamp: {stamp}\ngenerated: {dt.datetime.now().isoformat(timespec='minutes')}")
    if args.type != "audit-a2":
        parts.append("## Ratified pending amendments (prevail over the text they amend, K§4.3)\n\n"
                     + ratified_amendments())
    else:
        parts += [f"## {lbl}\n\n{p.read_text(encoding='utf-8')}" for lbl, p in files]
        parts.append("## GOVERNING DOCUMENTS")
    for i in order:
        parts.append(f"<!-- DOC {i}@{docs[i].version} ({rel(docs[i].path)}) -->\n{docs[i].body.strip()}")
    if args.type == "audit-a2":
        parts.append("## AUDIT FORMAT (reply in this format)\n\n```\n" +
                     code_block_in_section(docs["RS-CORE-03"], "4").replace(" A1 ===", " A2 ===", 1) + "\n```")
    else:
        parts += [f"## {lbl}\n\n{p.read_text(encoding='utf-8')}" for lbl, p in files]
    out = "\n\n---\n\n".join(parts) + "\n"
    size = len(out.encode("utf-8"))
    if args.o:
        Path(args.o).write_text(out, encoding="utf-8")
        print(f"Wrote {args.o}  ({size/1000:.1f} KB)")
    else:
        sys.stdout.write(out)
    print(f"stamp: {stamp}", file=sys.stderr)
    if size > 80_000:
        print("warning: load-set exceeds 80 KB target (L7§3.1)", file=sys.stderr)
    return 0


# ---------------------------------------------------------------- checksum
def cmd_checksum(args) -> int:
    text = Path(args.file).read_text(encoding="utf-8")
    body = "\n".join(l.rstrip() for l in text.splitlines()
                     if not l.strip().lower().startswith(("checksum:", "approvals:")))
    print("sha256:" + hashlib.sha256(body.strip().encode("utf-8")).hexdigest())
    return 0


# ---------------------------------------------------------------- scaffolding
def cmd_new_project(args) -> int:
    code = args.code.upper()
    if not re.fullmatch(rf"{args.domain}-[A-Z0-9]+", code):
        sys.exit(f"project code must look like {args.domain}-NAME (e.g. {args.domain}-MAIN)")
    root = PROJ / code
    if root.exists():
        sys.exit(f"{rel(root)} already exists")
    for d in PROJECT_DIRS:
        (root / d).mkdir(parents=True)
        (root / d / ".gitkeep").write_text("", encoding="utf-8")
    tpl = Doc(GOV / "domains" / args.domain / "PROFILE_TEMPLATE.md")
    body = re.sub(r"<PRJ code, e\.g\. [^>]+>", code, tpl.body)
    body = body.replace(f"- Project code: {args.domain}-…", f"- Project code: {code}")
    header = (f"---\nid: PRJ-{code}\ntitle: Project Profile — {args.name or code}\nlevel: profile\n"
              f"domain: {args.domain}\nstatus: draft\npurpose: Facts and parameters for {code} "
              f"(K§14.2). Principal fills in; no rules here.\n---\n")
    (root / "profile.md").write_text(header + body, encoding="utf-8")
    append_row(REG / "REGISTRY.md", "| Code |",
               [code, args.domain, args.name or "—", f"/projects/{code}/profile.md", "—", "planned"])
    print(f"Created {rel(root)}/ ({', '.join(PROJECT_DIRS)}) and profile.md; registered in REGISTRY.")
    print(f"Next: fill in {rel(root / 'profile.md')}, then verify its FACTS (RS-CORE-10§2).")
    return 0


def next_task_number(code: str) -> int:
    nums = [int(m.group(1)) for p in (PROJ / code / "briefs").glob(f"{code}-T-*")
            if (m := re.match(rf"{re.escape(code)}-T-(\d{{4}})", p.name))]
    reg = (REG / "REGISTRY.md").read_text(encoding="utf-8")
    nums += [int(n) for n in re.findall(rf"\|\s*{re.escape(code)}-T-(\d{{4}})\s*\|", reg)]
    return max(nums, default=0) + 1


def cmd_new_brief(args) -> int:
    docs = load_docs()
    code = args.project.upper()
    if not (PROJ / code).exists():
        sys.exit(f"project {code} not found — run new-project first")
    rs = docs.get(args.ruleset)
    if not rs or rs.level != "ruleset":
        sys.exit(f"unknown rule set {args.ruleset}")
    order, domain = loadset(docs, "execution", rs.id)
    stamp = stamp_of(docs, order)
    risk = (args.risk or rs.meta.get("risk") or "R1").upper()
    to = args.to or ("RES" if args.research else "EXEC")
    tid = f"{code}-T-{next_task_number(code):04d}"
    crit = re.sub(r"\*\*§[\d.]+\*\*\s*", "", rs.section("Acceptance criteria")).strip()
    fname = f"{tid}__{slugify(args.title)}__r1.md"
    text = f"""=== BRIEF {tid} ===
from: ORCH-{code}   to: {to}
project: {code}   risk: {risk}   rule set: {rs.id}@{rs.version}
stamp: {stamp}
model: <per L7§1, e.g. Claude Opus | Sonnet>   audit plan: {AUDIT_PLAN.get(risk, '<set per L4§2>')}
tools allowed: <none | web search | …>   deadline / budget: <…>
GOAL (why): <why this task matters — one or two lines>
DELIVERABLE (what, one sentence): {args.title}
INPUTS: <artifact IDs + excerpts; relevant profile values>
CONSTRAINTS: <cite clauses, e.g. {rs.id}§2.1>
ACCEPTANCE CRITERIA:
 1. Rule-set criteria ({rs.id}): {crit or '<see rule set>'}
 2. <task-specific criterion>
OUTPUT FORMAT: <per {rs.id} output section>
OUT OF SCOPE: <…>
RELEVANT DECISIONS / FACTS: <DR-…, F-… rows pasted, not whole registers>
=== END BRIEF ===

<!-- Before sending: run the self-sufficiency test (RS-CORE-01§3.7), then build the load-set:
python3 tools/kit.py pack --type execution --ruleset {rs.id} --profile projects/{code}/profile.md --brief projects/{code}/briefs/{fname} -o /tmp/pack_{tid}.md -->
"""
    out = PROJ / code / "briefs" / fname
    out.write_text(text, encoding="utf-8")
    append_row(REG / "REGISTRY.md", "| Task ID |",
               [tid, args.title, f"{rs.id}@{rs.version}", risk, "DRAFT", "—",
                AUDIT_PLAN.get(risk, "—").split(" (")[0], stamp, f"projects/{code}/briefs/{fname}", "—", "—", "—"])
    print(f"Created {rel(out)} and registered {tid} as DRAFT.")
    return 0


# ---------------------------------------------------------------- PR change control
def git(*a: str) -> str:
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def cmd_prcheck(args) -> int:
    changed = [l for l in git("diff", "--name-only", f"{args.base}...HEAD").splitlines() if l.strip()]
    errors, gov_changed = [], False
    for path in changed:
        p = ROOT / path
        if not path.startswith("governance/") or not path.endswith(".md") or not p.exists():
            continue
        if path in ("governance/INDEX.md", "governance/CHANGELOG.md") or "/archive/" in path:
            continue
        new = Doc(p)
        if new.level not in GOVERNED:
            continue
        gov_changed = True
        try:
            old = Doc(p, git("show", f"{args.base}:{path}"))
        except subprocess.CalledProcessError:
            continue  # new document
        strip = lambda t: re.sub(r"^status:.*$", "", t, flags=re.M)
        if strip(old.text) != strip(new.text) and old.version == new.version:
            errors.append(f"{new.id}: content changed but version stayed {new.version} (K§5.3, L1§7.2)")
    if gov_changed and "governance/CHANGELOG.md" not in changed:
        errors.append("governed documents changed but governance/CHANGELOG.md was not updated (L1§7.1)")
    print(f"prcheck vs {args.base}: {len(changed)} files changed, errors: {len(errors)}")
    for e in errors:
        print("  ERROR  ", e)
    return 1 if errors else 0


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("lint").set_defaults(fn=cmd_lint)
    sub.add_parser("index").set_defaults(fn=cmd_index)
    p = sub.add_parser("pack")
    p.add_argument("--type", required=True, choices=sorted(PROTOCOL_FOR))
    p.add_argument("--ruleset")
    p.add_argument("--domain", choices=DOMAINS)
    p.add_argument("--also", nargs="*", help="extra document IDs (e.g. the audited rule set)")
    p.add_argument("--profile"); p.add_argument("--brief"); p.add_argument("--output")
    p.add_argument("--note", help="audit-a2 only: file with project-specific instructions (e.g. DR-0013)")
    p.add_argument("-o", help="write to file instead of stdout")
    p.set_defaults(fn=cmd_pack)
    c = sub.add_parser("checksum"); c.add_argument("file"); c.set_defaults(fn=cmd_checksum)
    f = sub.add_parser("facts"); f.add_argument("--strict", action="store_true"); f.set_defaults(fn=cmd_facts)
    n = sub.add_parser("new-project")
    n.add_argument("--domain", required=True, choices=DOMAINS)
    n.add_argument("--code", required=True); n.add_argument("--name")
    n.set_defaults(fn=cmd_new_project)
    b = sub.add_parser("new-brief")
    b.add_argument("--project", required=True); b.add_argument("--ruleset", required=True)
    b.add_argument("--title", required=True); b.add_argument("--risk", choices=["R0", "R1", "R2", "R3"])
    b.add_argument("--to", choices=["EXEC", "RES", "WORK"])
    b.add_argument("--research", action="store_true", help="address to a Deep Research chat")
    b.set_defaults(fn=cmd_new_brief)
    r = sub.add_parser("prcheck"); r.add_argument("--base", required=True); r.set_defaults(fn=cmd_prcheck)
    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
