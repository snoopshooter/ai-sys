#!/usr/bin/env python3
"""ps_generate.py — Gemini generation runner for PS-MAIN (RS-PS-04, PS-MAIN-T-0012 r2, PS-MAIN-T-0015 r3).

Turns an APPROVED R1 Action Manifest (RS-CORE-08§4) plus an RS-PS-03 prompt-batch CSV
into Gemini images uploaded to Google Drive `01-generated/<run-id>/` (app-owned folder,
drive.file scope, DR-0060), and writes a provenance CSV + RUNLOG to projects/PS-MAIN/runs/
(text only; images never touch Git).

Usage
  python3 tools/ps_generate.py --dry-run projects/PS-MAIN/manifests/PS-MAIN-M-0001.md
  python3 tools/ps_generate.py --dry-run --strict projects/PS-MAIN/manifests/PS-MAIN-M-0001.md  # CI preflight
  python3 tools/ps_generate.py projects/PS-MAIN/manifests/PS-MAIN-M-0001.md     # Operator, in CI

Exit codes
  0 complete (every planned image generated)   1 finished with unfilled slots (safety blocks)
  2 refused (manifest/CSV/plan/environment)     3 stopped by a guard (cost cap, errors, block rate,
                                                  under-size, rate limit)
  4 unexpected state (Drive failure, internal error, cancellation)

Secrets are read only from the environment and are never printed, logged or written (L5§6).
Requires Python 3.11+, requests, Pillow (tools/requirements-generate.txt).
"""
from __future__ import annotations

import argparse
import base64
import csv
import datetime as dt
import hashlib
import io
import json
import os
import re
import signal
import subprocess
import sys
import time
import urllib.parse
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG = Path(__file__).resolve().parent / "config" / "ps-generate.json"

EXIT_OK, EXIT_GAPS, EXIT_REFUSED, EXIT_STOPPED, EXIT_UNEXPECTED = 0, 1, 2, 3, 4

PROVENANCE_COLUMNS = [
    "asset_id", "file_name", "shot_id", "variant", "image_index", "pilot",
    "prompt_sent", "negative_prompt_sent", "parameters", "tool", "model", "model_version",
    "aspect_ratio", "image_size_requested", "settings_sent", "width", "height", "mp",
    "mime", "detected_format", "bytes", "sha256", "seed", "datetime_utc", "run_id",
    "manifest_id", "cost_estimate_usd", "prompt_tokens", "candidates_tokens", "thoughts_tokens",
    "drive_file_id", "post_processing", "notes",
]

BATCH_COLUMNS = ["shot_id", "variant", "prompt", "negative_prompt", "parameters",
                 "aspect_ratio", "image_count", "pilot_flag"]


class Refusal(Exception):
    """Validation failed: nothing was called (exit 2)."""


class StopRun(Exception):
    """A guard tripped mid-run (exit 3)."""


class UnexpectedState(Exception):
    """Drive or other unexpected failure (exit 4, L5§4.2)."""


class _SessionGone(Exception):
    """Resumable upload session invalidated (404/410): restart it."""


# ---------------------------------------------------------------- secrets / logging
class Redactor:
    """Removes secret values (and their repr/JSON/URL-escaped forms) and secret-looking patterns
    from any text before it is shown or written."""

    PATTERNS = [
        (re.compile(r"(?i)([?&](?:key|api_key|access_token|refresh_token|client_secret|code)=)[^&\s\"']+"), r"\1[REDACTED]"),
        (re.compile(r"(?i)(x-goog-api-key[\"']?\s*[:=,]\s*[\"']?)[^\"'\s,})]+"), r"\1[REDACTED]"),
        (re.compile(r"(?i)([\"']?(?:access_token|refresh_token|client_secret|id_token|api_key)[\"']?\s*[:=]\s*[\"']?)[^\"'\s,}&]+"), r"\1[REDACTED]"),
        (re.compile(r"(?i)((?:Bearer|basic)\s+)[A-Za-z0-9._\-~+/=]+"), r"\1[REDACTED]"),
        (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "[REDACTED]"),
    ]

    def __init__(self) -> None:
        self._secrets: set[str] = set()

    def add(self, value: str | None) -> None:
        if not value:
            return
        forms = {value, value.strip(), repr(value)[1:-1], json.dumps(value)[1:-1],
                 urllib.parse.quote(value, safe=""), urllib.parse.quote_plus(value)}
        for f in forms:
            if f and len(f.strip()) >= 4:
                self._secrets.add(f)

    def __call__(self, text: Any) -> str:
        s = str(text)
        for secret in sorted(self._secrets, key=len, reverse=True):
            s = s.replace(secret, "[REDACTED]")
        for rx, repl in self.PATTERNS:
            s = rx.sub(repl, s)
        return s


class Log:
    def __init__(self, redactor: Redactor, stream=None) -> None:
        self.redact = redactor
        self.stream = stream
        self.lines: list[str] = []

    def __call__(self, msg: Any) -> None:
        line = self.redact(msg)
        self.lines.append(line)
        print(line, file=self.stream or sys.stdout, flush=True)


# ---------------------------------------------------------------- config / helpers
def load_config(path: Path | None = None) -> dict:
    return json.loads(Path(path or DEFAULT_CONFIG).read_text(encoding="utf-8"))


def utcnow() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def manifest_checksum(text: str) -> str:
    """Identical to tools/kit.py cmd_checksum: SHA-256 ignoring checksum:/approvals: lines."""
    body = "\n".join(l.rstrip() for l in text.splitlines()
                     if not l.strip().lower().startswith(("checksum:", "approvals:")))
    return "sha256:" + hashlib.sha256(body.strip().encode("utf-8")).hexdigest()


def slugify(*parts: str) -> str:
    s = "-".join(str(p) for p in parts)
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return re.sub(r"-{2,}", "-", s)


def resolve_in_repo(repo_root: Path, rel: str) -> Path:
    p = Path(rel)
    if p.is_absolute():
        raise Refusal(f"path must be repository-relative: {rel}")
    full = (repo_root / p).resolve()
    if repo_root.resolve() not in full.parents and full != repo_root.resolve():
        raise Refusal(f"path escapes the repository: {rel}")
    return full


def is_within(path: Path, folder: Path) -> bool:
    return folder.resolve() in path.resolve().parents


def code_version(repo_root: Path) -> str:
    """Git commit of the checked-out runner code (FND-N4 'operator model'); 'unknown' if not a Git checkout."""
    try:
        out = subprocess.run(["git", "-C", str(repo_root), "rev-parse", "HEAD"], capture_output=True, text=True,
                             timeout=10)
    except Exception:
        return "unknown"
    sha = out.stdout.strip()
    return sha[:12] if out.returncode == 0 and re.fullmatch(r"[0-9a-f]{40}", sha) else "unknown"


def _is_timeout(exc: BaseException) -> bool:
    return any("Timeout" in c.__name__ for c in type(exc).__mro__)


# ---------------------------------------------------------------- manifest
@dataclass
class Manifest:
    path: Path
    text: str
    id: str = ""
    risk: str = ""
    gate: str = ""
    gate_problem: str = ""
    approvals_line: str = ""
    approved: bool = False          # exact DR-0058(c) grammar (FND-N3)
    approved_prefix: bool = False   # `approvals: APPROVED <approver>` only (plain dry run preview)
    approver: str = ""
    checksum_declared: str = ""
    checksum_computed: str = ""
    batch_rel: str = ""
    batch_revision: int | None = None
    cost_cap: float | None = None
    min_mp: float | None = None
    model: str | None = None
    image_size: str | None = None
    continuation_of: int | None = None
    problems: list[str] = field(default_factory=list)


FIELD_START = re.compile(r"^\s*(project / target|objective:|source artifacts:|backup / export:|expected before:|actions:|canary:|"
                         r"expected after|rollback plan:|extra stop conditions|checksum:|approvals:|=== END MANIFEST)", re.I)


def _block(lines: list[str], start_rx: str) -> str:
    """Text of the template field starting with start_rx, up to the next template field."""
    out, on = [], False
    for line in lines:
        if not on and re.match(start_rx, line, re.I):
            on = True
            out.append(line.split(":", 1)[1] if ":" in line else "")
            continue
        if on:
            if FIELD_START.match(line):
                break
            out.append(line)
    return "\n".join(out)


def _single(rx: str, text: str, what: str, problems: list[str], flags=re.I) -> str | None:
    vals = {m.group(1) for m in re.finditer(rx, text, flags)}
    if len(vals) > 1:
        problems.append(f"{what}: conflicting values {sorted(vals)}")
        return None
    return vals.pop() if vals else None


GATES = ("ORCH", "PRINCIPAL")


def approvals_grammar(project: str) -> tuple[re.Pattern, re.Pattern]:
    """FND-N3 / DR-0058(c). Full grammar (for PS-MAIN exactly the brief's pattern):
    ^approvals:\\s*APPROVED\\s+(ORCH-PS-MAIN|Principal)\\s+\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}(:\\d{2})?Z\\s*$
    and the status/approver prefix alone, used only by the plain dry-run preview."""
    if not re.fullmatch(r"[A-Z0-9]+(?:-[A-Z0-9]+)*", project):
        raise Refusal(f"project code '{project}' is not of the form PRJ or PRJ-NAME")
    who = rf"(ORCH-{project}|Principal)"  # project code has no regex metacharacters (checked above)
    full = re.compile(rf"^approvals:\s*APPROVED\s+{who}\s+\d{{4}}-\d{{2}}-\d{{2}}T\d{{2}}:\d{{2}}(:\d{{2}})?Z\s*$")
    prefix = re.compile(rf"^approvals:\s*APPROVED\s+{who}(?=\s|$)")
    return full, prefix


def _parse_gate(text: str) -> tuple[str, str, list[str]]:
    """`gate:` must be exactly one token, ORCH or PRINCIPAL (FND-N3). The value is the rest of the line.
    Returns (gate or '', problem or '', well-formedness problems)."""
    vals = {mm.group(1).strip() for mm in re.finditer(r"\bgate:(.*)$", text, re.M)}
    if not vals:
        return "", "gate missing", []
    if len(vals) > 1:
        return "", "gate: conflicting values", [f"gate: conflicting values {sorted(vals)}"]
    raw = vals.pop()
    if not raw:
        return "", "gate missing", []
    if raw in GATES:
        return raw, "", []
    if len(raw.split()) != 1:
        return "", f"gate '{raw}' must be exactly one token, ORCH or PRINCIPAL", []
    return "", f"gate '{raw}' — R1 needs ORCH or PRINCIPAL", []


def parse_manifest(path: Path, project: str = "PS-MAIN") -> Manifest:
    text = path.read_text(encoding="utf-8")
    m = Manifest(path=path, text=text)
    lines = text.splitlines()
    head = re.search(r"^=== MANIFEST ([A-Z0-9]+-[A-Z0-9]+-M-\d{4}) ===\s*$", text, re.M)
    if not head:
        m.problems.append("no '=== MANIFEST <PRJ>-M-nnnn ===' header (RS-CORE-08§4)")
    else:
        m.id = head.group(1)
    if not re.search(r"^=== END MANIFEST ===\s*$", text, re.M):
        m.problems.append("no '=== END MANIFEST ===' footer")
    body_wo_approvals = "\n".join(l for l in lines if not l.strip().lower().startswith(("approvals:", "checksum:")))
    m.risk = _single(r"\brisk:\s*(R[0-3])\b", body_wo_approvals, "risk", m.problems) or ""
    m.gate, m.gate_problem, gate_wf = _parse_gate(body_wo_approvals)
    m.problems += gate_wf
    appr = [l for l in lines if l.strip().lower().startswith("approvals:")]
    if len(appr) != 1:
        m.problems.append(f"expected exactly one 'approvals:' line, found {len(appr)}")
    else:
        m.approvals_line = appr[0].strip()
        full, prefix = approvals_grammar(project)
        fm, pm = full.match(m.approvals_line), prefix.match(m.approvals_line)
        m.approved, m.approved_prefix = bool(fm), bool(pm)
        m.approver = (fm or pm).group(1) if (fm or pm) else ""
    cks = [l for l in lines if l.strip().lower().startswith("checksum:")]
    if len(cks) != 1:
        m.problems.append(f"expected exactly one 'checksum:' line, found {len(cks)}")
    else:
        mm = re.search(r"sha256:([0-9a-f]{64})\b", cks[0])
        m.checksum_declared = "sha256:" + mm.group(1) if mm else ""
    m.checksum_computed = manifest_checksum(text)

    actions = _block(lines, r"^\s*actions:")
    csvs = sorted(set(re.findall(r"([A-Za-z0-9_./\-]+\.csv)\b", actions)))
    if len(csvs) != 1:
        m.problems.append(f"actions: must name exactly one prompt-batch .csv file, found {len(csvs)} {csvs}")
    else:
        m.batch_rel = csvs[0]
        fr = re.search(r"__r(\d+)\.csv$", m.batch_rel)
        explicit = {int(x) for x in re.findall(r"\b(?:revision|rev)\.?\s*r?(\d+)\b", actions, re.I)}
        if not fr:
            m.problems.append("prompt-batch file name carries no revision '__r<n>.csv' (L3§7.2)")
        else:
            m.batch_revision = int(fr.group(1))
            if explicit and explicit != {m.batch_revision}:
                m.problems.append(f"prompt-batch revision in file name (r{m.batch_revision}) differs from the stated revision {sorted(explicit)}")

    extra = _block(lines, r"^\s*extra stop conditions")
    cap = _single(r"cost\s+cap\s*\(?\s*USD\s*\)?\s*[:=]?\s*([0-9]+(?:\.[0-9]+)?)", extra, "cost cap", m.problems)
    m.cost_cap = float(cap) if cap is not None else None
    mp = _single(r"min(?:imum)?\s+MP\s*[:=]?\s*([0-9]+(?:\.[0-9]+)?)", extra, "min MP", m.problems)
    m.min_mp = float(mp) if mp is not None else None
    m.model = _single(r"\bmodel\s*[:=]?\s*([a-z0-9][a-z0-9.\-]*[a-z0-9])", extra, "model", m.problems)
    size = _single(r"\bimageSize\s*[:=]?\s*([0-9.]+K)\b", extra, "imageSize", m.problems)
    m.image_size = size.upper() if size else None
    cont = _single(r"\bcontinuation\s+of\s+run\s+(\d+)\b", extra, "continuation of run", m.problems)
    m.continuation_of = int(cont) if cont is not None else None
    return m


APPROVAL_Z = re.compile(r"\b(\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2})(?::(\d{2}))?Z(?![\w:+-])")
APPROVAL_ANY = re.compile(r"\b\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?(?:Z|[+-]\d{2}:?\d{2})?)?")


def approval_time(line: str) -> tuple[dt.datetime | None, str]:
    """Approval timestamp in the DR-0058(c) form `YYYY-MM-DDTHH:MMZ` (seconds optional).
    Returns (UTC datetime, '') or (None, problem). Offsets and date-only forms are rejected,
    never guessed."""
    found = APPROVAL_ANY.findall(line or "")
    if not found:
        return None, "approval timestamp missing (DR-0058(c): `APPROVED ORCH-PS-MAIN YYYY-MM-DDTHH:MMZ`)"
    mm = APPROVAL_Z.search(line or "")
    if len(found) > 1:
        return None, f"more than one date on the approvals line: {found}"
    if not mm:
        return None, f"approval timestamp '{found[0]}' is not in UTC `YYYY-MM-DDTHH:MMZ` form (offsets/date-only not accepted)"
    try:
        d = dt.datetime.strptime(f"{mm.group(1)} {mm.group(2)}:{mm.group(3)}:{mm.group(4) or '00'}", "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None, f"approval timestamp '{mm.group(0)}' is not a valid date/time"
    return d.replace(tzinfo=dt.timezone.utc), ""


def approver_ok(m: Manifest, project: str) -> tuple[bool, str]:
    """L5§3.1/§3.3: gate is one token, ORCH or PRINCIPAL, and the approver token of the approvals line
    (DR-0058(c) grammar) is the matching one: ORCH → ORCH-<PRJ>, PRINCIPAL → Principal."""
    if m.gate not in GATES:
        return False, m.gate_problem or f"gate '{m.gate or 'missing'}' — R1 needs ORCH or PRINCIPAL"
    who = f"ORCH-{project}" if m.gate == "ORCH" else "Principal"
    ok = m.approver == who
    return ok, f"gate {m.gate} → approver '{who}' " + ("named" if ok else "NOT named in the approvals grammar")


# ---------------------------------------------------------------- prompt batch
@dataclass
class BatchRow:
    line: int
    shot_id: str
    variant: str
    prompt: str
    negative_prompt: str
    parameters: str
    aspect_ratio: str
    image_count: int
    pilot: bool
    seed: int | None = None


def _norm_header(h: str) -> str:
    return re.sub(r"[\s_\-]+", "_", h.strip().lower())


def parse_parameters(raw: str, supported: list[str]) -> tuple[dict, list[str]]:
    """`key=value; key=value`. Only supported keys are accepted; anything else is a refusal,
    because silently ignoring a parameter would make provenance misleading."""
    params, errs = {}, []
    raw = (raw or "").strip()
    if raw in ("", "-", "none", "n/a"):
        return params, errs
    for part in re.split(r"[;,]", raw):
        part = part.strip()
        if not part:
            continue
        if "=" not in part:
            errs.append(f"parameter '{part}' is not key=value")
            continue
        k, v = (x.strip() for x in part.split("=", 1))
        if k.lower() not in supported:
            errs.append(f"unsupported parameter '{k}' (supported: {', '.join(supported) or 'none'})")
            continue
        if k.lower() == "seed":
            if not re.fullmatch(r"\d{1,10}", v):
                errs.append(f"seed must be a non-negative integer, got '{v}'")
                continue
            params["seed"] = int(v)
    return params, errs


def load_batch(path: Path, cfg: dict, model: str) -> tuple[list[BatchRow], list[str]]:
    errs: list[str] = []
    rows: list[BatchRow] = []
    ratios = cfg["gemini"]["aspect_ratios"].get(model, [])
    supported = [s.lower() for s in cfg["gemini"].get("supported_parameters", [])]
    with path.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.reader(fh)
        try:
            header = [_norm_header(h) for h in next(reader)]
        except StopIteration:
            return [], ["prompt-batch CSV is empty"]
        missing = [c for c in BATCH_COLUMNS if c not in header]
        if missing:
            return [], [f"prompt-batch CSV lacks columns {missing} (RS-PS-03§3.1)"]
        idx = {c: header.index(c) for c in BATCH_COLUMNS}
        seen: set[tuple[str, str]] = set()
        for n, rec in enumerate(reader, start=2):
            if not any(x.strip() for x in rec):
                continue
            rec = rec + [""] * (len(header) - len(rec))
            g = {c: rec[idx[c]].strip() for c in BATCH_COLUMNS}
            where = f"CSV line {n}"
            if not g["shot_id"] or not g["variant"]:
                errs.append(f"{where}: shot ID and variant are required")
            if not g["prompt"]:
                errs.append(f"{where}: empty prompt")
            if (g["shot_id"], g["variant"]) in seen:
                errs.append(f"{where}: duplicate shot ID + variant {g['shot_id']}/{g['variant']}")
            seen.add((g["shot_id"], g["variant"]))
            if g["aspect_ratio"] not in ratios:
                errs.append(f"{where}: aspect ratio '{g['aspect_ratio']}' not in the configured list for {model}")
            if not re.fullmatch(r"[1-9]\d*", g["image_count"]):
                errs.append(f"{where}: image count must be a positive integer, got '{g['image_count']}'")
            pf = g["pilot_flag"].lower()
            if pf not in ("yes", "no", "y", "n", "true", "false", "1", "0", ""):
                errs.append(f"{where}: pilot flag '{g['pilot_flag']}' not yes/no")
            params, perrs = parse_parameters(g["parameters"], supported)
            errs += [f"{where}: {e}" for e in perrs]
            rows.append(BatchRow(
                line=n, shot_id=g["shot_id"], variant=g["variant"], prompt=g["prompt"],
                negative_prompt=g["negative_prompt"], parameters=g["parameters"],
                aspect_ratio=g["aspect_ratio"],
                image_count=int(g["image_count"]) if g["image_count"].isdigit() else 0,
                pilot=pf in ("yes", "y", "true", "1"), seed=params.get("seed")))
    if not rows and not errs:
        errs.append("prompt-batch CSV has no data rows")
    return rows, errs


def build_prompt(prompt: str, negative: str) -> tuple[str, str]:
    """Gemini has no negative-prompt field: append an 'Avoid: …' sentence.
    Returns (full text sent, the Avoid sentence exactly as sent or '')."""
    base = prompt.strip()
    neg = (negative or "").strip()
    if not neg:
        return base, ""
    neg = neg.rstrip(" .;,")
    avoid = f"Avoid: {neg}."
    if base and base[-1] not in ".!?":
        base += "."
    return f"{base} {avoid}", avoid


# ---------------------------------------------------------------- prior runs (FND-6)
RUNLOG_RX = r"{mid}__run-(\d+)-[0-9TZ]+-runlog__r1\.md$"


def prior_runs(runs_dir: Path, manifest_id: str) -> list[tuple[int, int]]:
    """(run number, images generated) for every RUNLOG of this manifest in runs_dir."""
    out = []
    if not runs_dir.exists():
        return out
    rx = re.compile(RUNLOG_RX.format(mid=re.escape(manifest_id)))
    for p in runs_dir.iterdir():
        mm = rx.match(p.name)
        if not mm:
            continue
        g = re.search(r"^generated:\s*(\d+)\s*$", p.read_text(encoding="utf-8", errors="ignore"), re.M)
        out.append((int(mm.group(1)), int(g.group(1)) if g else 1))  # unreadable count → treat as spent
    return sorted(out)


# ---------------------------------------------------------------- asset counter
ASSET_RX_TMPL = r"{prj}-A-(\d{{4}})"


class AssetCounter:
    """Allocates <PRJ>-A-<nnnn> numbers. The counter file holds the last number allocated.
    The next number is above both the counter and every <PRJ>-A-nnnn already mentioned in the
    scanned files, so a number is never reused (DL-PS-1§6.3). Each allocation is persisted
    before the number is used.

    FND-N1: the runner scans only the files matched by config `paths.id_scan_globs`
    (provenance CSVs in the runs folder and tools/state/), so example IDs in documents no longer
    create gaps. `scan_dirs` (whole folders, recursive) is kept for direct callers."""

    def __init__(self, path: Path, project: str, scan_dirs: list[Path] | None = None,
                 scan_globs: list[str] | None = None, root: Path | None = None) -> None:
        self.path = path
        self.project = project
        self.scan_dirs = list(scan_dirs or [])
        self.scan_globs = list(scan_globs or [])
        self.root = root
        self.rx = re.compile(ASSET_RX_TMPL.format(prj=re.escape(project)))
        self._repo_max: int | None = None  # scanned once per process; later numbers are in the counter file

    def _file_value(self) -> int:
        if not self.path.exists():
            return 0
        raw = self.path.read_text(encoding="utf-8").strip()
        if not re.fullmatch(r"\d{1,4}", raw):
            raise Refusal(f"asset counter {self.path} is not a number: {raw[:20]!r}")
        return int(raw)

    def _max_in_repo(self) -> int:
        if self._repo_max is not None:
            return self._repo_max
        best = 0
        for p in self.scanned_files():
            for mm in self.rx.finditer(p.name + "\n" + p.read_text(encoding="utf-8", errors="ignore")):
                best = max(best, int(mm.group(1)))
        self._repo_max = best
        return best

    def scanned_files(self) -> list[Path]:
        files: set[Path] = set()
        for d in self.scan_dirs:
            if d.exists():
                files.update(p for p in d.rglob("*") if p.is_file()
                             and p.suffix.lower() in (".md", ".csv", ".txt", ".json", ".yml", ".yaml"))
        if self.scan_globs:
            if self.root is None:
                raise Refusal("asset counter: scan_globs need a repository root")
            for pat in self.scan_globs:
                if Path(pat).is_absolute() or ".." in Path(pat).parts:
                    raise Refusal(f"id_scan_globs entry must be repository-relative: {pat}")
                files.update(p for p in self.root.glob(pat) if p.is_file() and p.suffix != ".tmp")
        return sorted(files)

    def peek(self, n: int) -> list[str]:
        start = max(self._file_value(), self._max_in_repo()) + 1
        return [f"{self.project}-A-{i:04d}" for i in range(start, start + n)]

    def allocate(self) -> str:
        nxt = max(self._file_value(), self._max_in_repo()) + 1
        if nxt > 9999:
            raise UnexpectedState("asset counter exhausted (4 digits)")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(f"{nxt:04d}\n", encoding="utf-8")
        os.replace(tmp, self.path)
        return f"{self.project}-A-{nxt:04d}"


# ---------------------------------------------------------------- plan / validation
@dataclass
class Plan:
    manifest: Manifest
    rows: list[BatchRow]
    model: str
    image_size: str
    min_mp: float
    price: float | None
    total_images: int
    estimate: float
    batch_path: Path | None
    batch_sha256: str
    run_number: int
    checks: list[tuple[str, bool, str]]
    warnings: list[str]

    @property
    def ok(self) -> bool:
        return all(ok for _, ok, _ in self.checks)


def build_plan(manifest_path: Path, cfg: dict, repo_root: Path, strict: bool, now: dt.datetime | None = None) -> Plan:
    """strict=True applies every real-run check (used by real runs and `--dry-run --strict`)."""
    now = now or utcnow()
    checks: list[tuple[str, bool, str]] = []
    warnings: list[str] = []
    g = cfg["guards"]
    prj = cfg["project"]
    m = parse_manifest(manifest_path, prj)
    checks.append(("manifest well-formed", not m.problems, "; ".join(m.problems) or "ok"))
    checks.append(("manifest project", m.id.startswith(prj + "-M-"), m.id or "no id"))
    if strict:
        mdir = resolve_in_repo(repo_root, cfg["paths"]["manifests_dir"])
        inside = is_within(manifest_path, mdir) and manifest_path.name.startswith(m.id or "\0")
        checks.append(("manifest filed in " + cfg["paths"]["manifests_dir"], inside and not m.id.endswith("-M-0000"),
                       str(manifest_path)))
    grammar = f"`approvals: APPROVED ORCH-{prj}|Principal YYYY-MM-DDTHH:MM[:SS]Z`"
    if strict or not m.approved_prefix:
        checks.append(("approvals: APPROVED (L5§3, DR-0058(c) grammar)", m.approved,
                       (m.approvals_line or "missing") + ("" if m.approved else f" — not in the exact form {grammar}")))
    else:  # plain dry run: preview tolerates a non-conforming tail, like the timestamp (FND-N3)
        checks.append(("approvals: APPROVED (L5§3, DR-0058(c) grammar)", True, m.approvals_line))
        if not m.approved:
            warnings.append(f"approvals line is not in the exact form {grammar} — a real run will refuse")
    ok_who, why_who = approver_ok(m, prj)
    checks.append(("gate and approver match (L5§3.1)", ok_who, why_who))
    when, problem = approval_time(m.approvals_line)
    if when is not None:
        age_h = (now - when).total_seconds() / 3600
        if age_h < -g["max_approval_future_min"] / 60:
            problem = f"approval timestamp {when.strftime('%Y-%m-%dT%H:%MZ')} is {-age_h * 60:.0f} min in the future"
        elif age_h > g["max_approval_age_h"]:
            problem = f"approval {when.strftime('%Y-%m-%dT%H:%MZ')} expired ({age_h:.1f} h > {g['max_approval_age_h']} h, L5§3.4)"
    detail = problem or f"approved {when.strftime('%Y-%m-%dT%H:%MZ')}, {(now - when).total_seconds() / 3600:.1f} h ago"
    if strict:
        checks.append(("approval timestamp valid and < 72 h (L5§3.4, DR-0058(c))", not problem, detail))
    elif problem:
        warnings.append(f"{problem} — a real run will refuse")
    checks.append(("risk R1 (RS-PS-04§1.1, L5§3.1)", m.risk == "R1", m.risk or "missing"))
    cks_ok = bool(m.checksum_declared) and m.checksum_declared == m.checksum_computed
    checks.append(("checksum matches (RS-CORE-08§3.6)", cks_ok,
                   "ok" if cks_ok else f"declared {m.checksum_declared or 'none'} vs computed {m.checksum_computed}"))
    checks.append(("cost cap USD set (DR-0007)", m.cost_cap is not None and m.cost_cap > 0,
                   f"{m.cost_cap}" if m.cost_cap is not None else "missing 'cost cap USD <n>' in extra stop conditions"))

    runs = prior_runs(resolve_in_repo(repo_root, cfg["paths"]["runs_dir"]), m.id) if m.id else []
    run_number = max((n for n, _ in runs), default=0) + 1
    spent_runs = [n for n, gen in runs if gen > 0]
    if spent_runs:
        latest = max(spent_runs)
        ok = m.continuation_of == latest
        checks.append(("no earlier run of this manifest generated images (FND-6)", ok,
                       f"run(s) {spent_runs} already generated images; "
                       + ("continuation of run %d declared" % latest if ok else
                          f"needs a re-approved manifest with 'continuation of run {latest}'")))
    elif m.continuation_of is not None:
        checks.append(("continuation refers to an earlier run", False,
                       f"'continuation of run {m.continuation_of}' but no run of {m.id} generated images"))

    gm = cfg["gemini"]
    model = m.model or gm["default_model"]
    size = m.image_size or gm["default_image_size"]
    if not m.model:
        warnings.append(f"model not set in manifest; default {model} used")
    if not m.image_size:
        warnings.append(f"imageSize not set in manifest; default {size} used")
    prices = cfg["prices_usd_per_image"]
    checks.append(("model allowed", model in prices and model in gm["aspect_ratios"], model))
    checks.append(("imageSize allowed", size in gm["image_sizes"], size))
    price = prices.get(model, {}).get(size) if isinstance(prices.get(model), dict) else None
    checks.append(("price known (F-0044)", price is not None, f"USD {price}/image" if price is not None else f"no price for {model} {size}"))
    exp = prices.get("_expires")
    if exp and now.date().isoformat() > exp:
        warnings.append(f"price fact expired on {exp} (L6§5.3): estimate flagged")
    min_mp = m.min_mp if m.min_mp is not None else g["default_min_mp"]

    rows: list[BatchRow] = []
    batch_path, batch_sha = None, ""
    if m.batch_rel:
        try:
            batch_path = resolve_in_repo(repo_root, m.batch_rel)
        except Refusal as e:
            checks.append(("prompt batch path", False, str(e)))
        if batch_path is not None:
            exists = batch_path.is_file()
            checks.append(("prompt batch exists", exists, m.batch_rel))
            if strict and exists:
                root = resolve_in_repo(repo_root, cfg["paths"]["batch_root"])
                checks.append(("prompt batch filed under " + cfg["paths"]["batch_root"], is_within(batch_path, root), m.batch_rel))
            if exists:
                batch_sha = hashlib.sha256(batch_path.read_bytes()).hexdigest()
                rows, errs = load_batch(batch_path, cfg, model)
                checks.append(("prompt batch valid (RS-PS-03§3.1)", not errs, "; ".join(errs) or f"{len(rows)} rows"))
    else:
        checks.append(("prompt batch named with revision", False, "see manifest problems"))
    total = sum(r.image_count for r in rows)
    estimate = round(total * (price or 0.0), 4)
    margin = g["cost_safety_margin"]
    if m.cost_cap is not None and price is not None:
        checks.append((f"estimate + {margin:.0%} margin within cost cap", estimate * (1 + margin) <= m.cost_cap + 1e-9,
                       f"USD {estimate:.3f} (+{margin:.0%} = {estimate * (1 + margin):.3f}) for {total} images vs cap USD {m.cost_cap:.2f}"))
    return Plan(m, rows, model, size, min_mp, price, total, estimate, batch_path, batch_sha, run_number, checks, warnings)


def print_plan(plan: Plan, cfg: dict, counter: AssetCounter, run_id: str, log: Callable, dry: bool, strict: bool) -> None:
    m = plan.manifest
    log(("DRY RUN — no network calls" + (" (strict: real-run checks)" if strict else "") if dry else "PLAN")
        + f" · run {plan.run_number} · {run_id}")
    shown = m.path.relative_to(REPO_ROOT) if is_within(m.path, REPO_ROOT) else m.path
    log(f"manifest: {shown} · id {m.id or '?'} · risk {m.risk or '?'} · gate {m.gate or '?'}")
    log(f"prompt batch: {m.batch_rel or '?'} · revision r{m.batch_revision} · sha256 {plan.batch_sha256[:16] or '?'}…")
    log(f"model: {plan.model} · imageSize {plan.image_size} · min MP {plan.min_mp} (first {cfg['guards']['min_mp_check_first_n']} images)")
    price = f"USD {plan.price:.3f}" if plan.price is not None else "unknown"
    cap = f"USD {m.cost_cap:.2f}" if m.cost_cap is not None else "missing"
    log(f"rows: {len(plan.rows)} · images planned: {plan.total_images} · price/image {price} · "
        f"estimated cost USD {plan.estimate:.3f} · cost cap {cap} (safety margin {cfg['guards']['cost_safety_margin']:.0%})")
    d = cfg["drive"]
    target = d["generated_folder_id"] or f"the single app-created '{d['generated_subfolder']}' folder (created in My Drive root if none)"
    log(f"drive path: {d['generated_subfolder']} = {target} / {run_id}/ "
        f"({'planned — nothing created in dry run' if dry else 'resolved at preflight'})")
    log("files (asset numbers provisional until allocated at run time; extension from the returned image type):")
    ids = counter.peek(plan.total_images)
    k = 0
    for r in plan.rows:
        sent, _ = build_prompt(r.prompt, r.negative_prompt)
        for i in range(1, r.image_count + 1):
            name = f"{ids[k]}_{slugify(r.shot_id, 'v' + r.variant, f'i{i}')}.<ext>"
            log(f"  {name}  ← {r.shot_id}/{r.variant} #{i} · {r.aspect_ratio} · seed {r.seed if r.seed is not None else 'n/a'}"
                f"{' · pilot' if r.pilot else ''}")
            k += 1
        log(f"    prompt sent: {sent}")
    for w in plan.warnings:
        log(f"WARNING: {w}")
    log("checks:")
    for name, ok, detail in plan.checks:
        log(f"  [{'PASS' if ok else 'FAIL'}] {name} — {detail}")
    log("result: " + ("all checks PASS" if plan.ok else "REFUSED — fix the FAIL items"))


# ---------------------------------------------------------------- Gemini
@dataclass
class GenResult:
    kind: str  # image | blocked | noimage | error | ratelimit
    billed: bool = False
    data: bytes = b""
    mime: str = ""
    model_version: str = ""
    detail: str = ""
    settings: dict = field(default_factory=dict)
    usage: dict = field(default_factory=dict)
    notes: list = field(default_factory=list)


USAGE_KEYS = {"prompt": "promptTokenCount", "candidates": "candidatesTokenCount",
              "thoughts": "thoughtsTokenCount", "total": "totalTokenCount"}


class GeminiClient:
    def __init__(self, session, cfg: dict, api_key: str, redact: Redactor) -> None:
        self.s, self.cfg, self.key, self.redact = session, cfg["gemini"], api_key, redact

    def generate(self, model: str, text: str, aspect: str, size: str, seed: int | None) -> GenResult:
        gen_cfg: dict = {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": aspect, "imageSize": size}}
        if seed is not None:
            gen_cfg["seed"] = seed
        body = {"contents": [{"parts": [{"text": text}]}], "generationConfig": gen_cfg}
        url = self.cfg["endpoint"].format(model=model)
        try:
            resp = self.s.post(url, headers={self.cfg["api_key_header"]: self.key, "Content-Type": "application/json"},
                               json=body, timeout=self.cfg["timeout_s"])
        except Exception as e:  # network-level failure; a client timeout may still be billed (FND-9)
            return GenResult("error", billed=_is_timeout(e), detail=self.redact(f"{type(e).__name__}: {e}"), settings=gen_cfg)
        body_text = str(getattr(resp, "text", "") or "")
        if resp.status_code == 429 or (resp.status_code != 200 and any(k in body_text for k in self.cfg["rate_limit_markers"])):
            return GenResult("ratelimit", detail=self.redact(f"HTTP {resp.status_code}: {body_text[:300]}"), settings=gen_cfg)
        if resp.status_code != 200:
            return GenResult("error", detail=self.redact(f"HTTP {resp.status_code}: {body_text[:300]}"), settings=gen_cfg)
        try:
            payload = resp.json()
        except Exception:
            payload = None
        if not isinstance(payload, dict):
            return GenResult("error", billed=True, detail="HTTP 200 with a body that is not a JSON object", settings=gen_cfg)
        try:
            return self._parse(payload, gen_cfg)
        except Exception as e:  # malformed structure: count as billed error, never crash the run
            return GenResult("error", billed=True, detail=f"malformed response ({type(e).__name__})", settings=gen_cfg)

    def _parse(self, payload: dict, gen_cfg: dict) -> GenResult:
        version = str(payload.get("modelVersion") or "")
        um = payload.get("usageMetadata") or {}
        usage = {k: int(um.get(v) or 0) for k, v in USAGE_KEYS.items()} if isinstance(um, dict) else {}
        block = (payload.get("promptFeedback") or {}).get("blockReason")
        cands = payload.get("candidates") or []
        finish = (cands[0].get("finishReason") if cands else "") or ""
        if block or finish in self.cfg["safety_finish_reasons"]:
            return GenResult("blocked", billed=True, model_version=version, settings=gen_cfg, usage=usage,
                             detail=f"blockReason={block or '-'} finishReason={finish or '-'}")
        parts = ((cands[0].get("content") or {}).get("parts") or []) if cands else []
        images, thought_images = [], 0
        for part in parts:
            inline = part.get("inlineData") or part.get("inline_data")
            if not (inline and inline.get("data")):
                continue
            if part.get("thought") is True:  # interim "thinking" image — never the deliverable (FND-10)
                thought_images += 1
                continue
            images.append(inline)
        notes = []
        if thought_images:
            notes.append(f"{thought_images} thought image part(s) skipped")
        if len(images) > 1:
            notes.append(f"{len(images)} image parts returned; last kept")
        if not images:
            return GenResult("noimage", billed=True, model_version=version, settings=gen_cfg, usage=usage, notes=notes,
                             detail=f"no final image part (finishReason={finish or '-'})")
        inline = images[-1]
        try:
            data = base64.b64decode(inline["data"], validate=True)
        except Exception:
            return GenResult("error", billed=True, detail="image data is not valid base64", settings=gen_cfg, usage=usage)
        return GenResult("image", billed=True, data=data, settings=gen_cfg, model_version=version, usage=usage,
                         notes=notes, mime=str(inline.get("mimeType") or inline.get("mime_type") or ""))


# ---------------------------------------------------------------- Drive
class DriveClient:
    FOLDER = "application/vnd.google-apps.folder"
    RATE_REASONS = ("rateLimitExceeded", "userRateLimitExceeded", "RESOURCE_EXHAUSTED")

    def __init__(self, session, cfg: dict, client_id: str, client_secret: str, refresh_token: str,
                 redact: Redactor, sleep: Callable = time.sleep, clock: Callable = time.monotonic) -> None:
        self.s, self.cfg, self.redact, self.sleep, self.clock = session, cfg["drive"], redact, sleep, clock
        self._cid, self._csec, self._rt = client_id, client_secret, refresh_token
        self._token = ""
        self._expires_at = 0.0
        self.refreshes = 0

    def _rate_limited(self, resp) -> bool:
        if resp.status_code == 429:
            return True
        return resp.status_code == 403 and any(r in str(getattr(resp, "text", "")) for r in self.RATE_REASONS)

    def _json(self, resp, what: str) -> dict:
        try:
            data = resp.json()
        except Exception:
            data = None
        if not isinstance(data, dict):
            raise UnexpectedState(f"Drive {what}: response is not a JSON object")
        return data

    def _ensure_token(self) -> None:
        if not self._token or self.clock() >= self._expires_at - self.cfg["token_refresh_margin_s"]:
            self.refresh()

    def _call(self, method: str, url: str, what: str, auth: bool = True, headers: dict | None = None,
              gone: tuple = (), **kw):
        last, attempt, refreshed_on_401 = "", 0, False
        while True:
            if auth:
                self._ensure_token()
            h = dict(headers or {})
            if auth:
                h["Authorization"] = f"Bearer {self._token}"
            try:
                resp = getattr(self.s, method)(url, headers=h, timeout=self.cfg["timeout_s"], **kw)
            except Exception as e:
                last = self.redact(f"{type(e).__name__}: {e}")
            else:
                if resp.status_code < 300:
                    return resp
                if resp.status_code == 401 and auth and not refreshed_on_401:
                    refreshed_on_401 = True
                    self.refresh()  # token invalidated early: refresh once and retry (FND-1)
                    continue
                if resp.status_code in gone:
                    raise _SessionGone(f"HTTP {resp.status_code}")
                if self._rate_limited(resp):  # DR-0062: rate limit stops the run
                    raise StopRun(self.redact(f"Drive rate limit during {what}: HTTP {resp.status_code}"))
                last = self.redact(f"HTTP {resp.status_code}: {str(getattr(resp, 'text', ''))[:300]}")
                if resp.status_code not in (500, 502, 503, 504):
                    raise UnexpectedState(f"Drive {what} failed: {last}")
            if attempt >= self.cfg["max_retries"]:
                raise UnexpectedState(f"Drive {what} failed: {last}")
            attempt += 1
            self.sleep(2 ** attempt)

    def refresh(self) -> None:
        resp = self._call("post", self.cfg["token_url"], "token refresh", auth=False, data={
            "client_id": self._cid, "client_secret": self._csec,
            "refresh_token": self._rt, "grant_type": "refresh_token"})
        data = self._json(resp, "token refresh")
        tok = data.get("access_token", "")
        if not tok:
            raise UnexpectedState("Drive token refresh returned no access token")
        self.redact.add(tok)
        self._token = tok
        try:
            life = float(data.get("expires_in") or 3600)
        except (TypeError, ValueError):
            life = 3600.0
        self._expires_at = self.clock() + life
        self.refreshes += 1

    def resolve_generated_folder(self) -> tuple[str, str]:
        """DR-0060: configured ID, else the single app-created folder by name, else create it in My Drive root.
        Returns (folder id, how)."""
        fid = self.cfg.get("generated_folder_id") or ""
        name = self.cfg["generated_subfolder"]
        if fid:
            resp = self._call("get", f"{self.cfg['api_base']}/files/{fid}", "folder check",
                              params={"fields": "id,name,mimeType,trashed", "supportsAllDrives": "true"})
            meta = self._json(resp, "folder check")
            if meta.get("mimeType") != self.FOLDER or meta.get("trashed"):
                raise UnexpectedState(f"configured generated_folder_id {fid} is not a live folder")
            return fid, "configured"
        q = f"name = '{name}' and mimeType = '{self.FOLDER}' and trashed = false"
        resp = self._call("get", self.cfg["api_base"] + "/files", "folder lookup",
                          params={"q": q, "fields": "files(id,name)", "spaces": "drive"})
        files = self._json(resp, "folder lookup").get("files", [])
        if len(files) > 1:
            raise UnexpectedState(f"{len(files)} app-created '{name}' folders found; set drive.generated_folder_id")
        if len(files) == 1:
            return files[0]["id"], "found (app-created)"
        return self.create_folder(None, name), "created in My Drive root"

    def create_folder(self, parent: str | None, name: str) -> str:
        meta: dict = {"name": name, "mimeType": self.FOLDER}
        if parent:
            meta["parents"] = [parent]
        resp = self._call("post", self.cfg["api_base"] + "/files", "folder create",
                          params={"supportsAllDrives": "true", "fields": "id"}, json=meta)
        fid = self._json(resp, "folder create").get("id")
        if not fid:
            raise UnexpectedState("Drive folder create returned no id")
        return fid

    def upload(self, parent: str, name: str, data: bytes, mime: str, description: str) -> str:
        ctype = mime or "application/octet-stream"
        for session_try in range(2):  # restart the resumable session once if it was invalidated
            init = self._call("post", self.cfg["upload_base"] + "/files", "upload init",
                              headers={"X-Upload-Content-Type": ctype, "X-Upload-Content-Length": str(len(data))},
                              params={"uploadType": "resumable", "supportsAllDrives": "true", "fields": "id"},
                              json={"name": name, "parents": [parent], "description": description})
            loc = init.headers.get("Location") or init.headers.get("location")
            if not loc:
                raise UnexpectedState("Drive upload init returned no session URL")
            try:
                resp = self._call("put", loc, "upload", headers={"Content-Type": ctype}, data=data, gone=(404, 410))
            except _SessionGone:
                if session_try == 0:
                    continue
                raise UnexpectedState("Drive upload session invalidated twice")
            fid = self._json(resp, "upload").get("id")
            if not fid:
                raise UnexpectedState("Drive upload returned no file id")
            return fid
        raise UnexpectedState("Drive upload failed")  # pragma: no cover


# ---------------------------------------------------------------- run
def measure(data: bytes) -> tuple[int, int, str]:
    from PIL import Image  # imported lazily so --dry-run needs no Pillow
    with Image.open(io.BytesIO(data)) as im:  # read only; bytes are saved exactly as returned
        return im.width, im.height, (im.format or "").lower()


EXT = {"png": "png", "jpeg": "jpg", "jpg": "jpg", "webp": "webp"}


@dataclass
class Stats:
    """FND-N5: `generated` = images returned by Gemini (paid); `stored` = images uploaded to Drive.
    per_row[(shot, variant)] = [planned, generated, blocked, stored]."""
    attempts: int = 0
    generated: int = 0
    stored: int = 0
    upload_failed: int = 0
    last_asset: str = ""
    canary: list = field(default_factory=list)  # (asset_id, mp) of the first min_mp_check_first_n images
    blocked: int = 0
    errors: int = 0
    noimage: int = 0
    spent: float = 0.0
    consecutive_errors: int = 0
    tokens: dict = field(default_factory=lambda: {k: 0 for k in USAGE_KEYS})
    per_row: dict = field(default_factory=dict)
    failures: list = field(default_factory=list)
    undersize: list = field(default_factory=list)


class Runner:
    def __init__(self, plan: Plan, cfg: dict, repo_root: Path, run_id: str, gemini: GeminiClient,
                 drive: DriveClient, counter: AssetCounter, log: Log, sleep: Callable = time.sleep) -> None:
        self.plan, self.cfg, self.repo_root, self.run_id = plan, cfg, repo_root, run_id
        self.gemini, self.drive, self.counter, self.log, self.sleep = gemini, drive, counter, log, sleep
        self.stats = Stats()
        runs = resolve_in_repo(repo_root, cfg["paths"]["runs_dir"])
        runs.mkdir(parents=True, exist_ok=True)
        stem = f"{plan.manifest.id}__run-{plan.run_number}-{run_id.rsplit('-', 1)[-1]}"
        self.prov_path = runs / f"{stem}-provenance__r1.csv"
        self.runlog_path = runs / f"{stem}-runlog__r1.md"
        self.gen_folder_id, self.gen_folder_how, self.folder_id = "", "", ""
        self.code_version = code_version(repo_root)  # FND-N4: operator model = script@git sha
        self.started = utcnow()

    def _write_row(self, fh, writer, row: dict) -> None:
        writer.writerow(row)
        fh.flush()
        os.fsync(fh.fileno())

    def _fail(self, r: BatchRow, i: int, kind: str, detail: str) -> None:
        self.stats.failures.append((r.shot_id, r.variant, i, self.stats.attempts, kind, detail))
        self.log(f"  {kind}: {r.shot_id}/{r.variant} #{i} — {detail}")

    def run(self) -> tuple[int, str]:
        p, g, st = self.plan, self.cfg["guards"], self.stats
        cap = p.manifest.cost_cap or 0.0
        margin = g["cost_safety_margin"]
        with self.prov_path.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=PROVENANCE_COLUMNS)
            writer.writeheader()
            fh.flush()
            # preflight: Drive auth + folders before spending anything (L5§4.1)
            self.drive.refresh()
            self.gen_folder_id, self.gen_folder_how = self.drive.resolve_generated_folder()
            self.log(f"drive: {self.cfg['drive']['generated_subfolder']} = {self.gen_folder_id} ({self.gen_folder_how})")
            self.folder_id = self.drive.create_folder(self.gen_folder_id, self.run_id)
            self.log(f"drive: created {self.cfg['drive']['generated_subfolder']}/{self.run_id} = {self.folder_id}")
            for r in p.rows:
                key = (r.shot_id, r.variant)
                st.per_row[key] = [r.image_count, 0, 0, 0]  # planned, generated, blocked, stored (FND-N5)
                sent, avoid = build_prompt(r.prompt, r.negative_prompt)  # fixed for the run (RS-PS-04§2.2)
                for i in range(1, r.image_count + 1):
                    while True:
                        if (st.spent + p.price) * (1 + margin) > cap + 1e-9:
                            raise StopRun(f"cost cap: next image (USD {p.price:.3f}) would exceed cap USD {cap:.2f} "
                                          f"with the {margin:.0%} safety margin (spent estimate USD {st.spent:.3f})")
                        st.attempts += 1
                        res = self.gemini.generate(p.model, sent, r.aspect_ratio, p.image_size, r.seed)
                        if res.billed:
                            st.spent = round(st.spent + p.price, 6)
                        for k in USAGE_KEYS:
                            st.tokens[k] += int(res.usage.get(k, 0))
                        if res.kind == "ratelimit":
                            self._fail(r, i, "rate-limit", res.detail)
                            raise StopRun(f"Gemini rate limit / quota: {res.detail}")
                        if res.kind == "image":
                            st.consecutive_errors = 0
                            st.generated += 1  # paid image returned (FND-N5)
                            st.per_row[key][1] += 1
                            self._store(fh, writer, r, i, sent, avoid, res)  # counts `stored` on upload
                            self._check_block_rate()
                            break
                        if res.kind == "blocked":
                            st.blocked += 1
                            st.per_row[key][2] += 1
                            self._fail(r, i, "safety-block", res.detail)
                            self._check_block_rate()
                            break  # prompts are never edited mid-run; the slot stays unfilled
                        if res.kind == "noimage":
                            st.noimage += 1
                        else:
                            st.errors += 1
                        st.consecutive_errors += 1
                        self._fail(r, i, res.kind, res.detail + (f" ({'; '.join(res.notes)})" if res.notes else ""))
                        self._check_block_rate()
                        if st.consecutive_errors >= g["max_consecutive_errors"]:
                            raise StopRun(f"{st.consecutive_errors} consecutive API errors")
                        back = g["retry_backoff_s"]
                        self.sleep(back[min(st.consecutive_errors - 1, len(back) - 1)])
        gaps = sum(v[0] - v[3] for v in st.per_row.values())
        return (EXIT_GAPS if gaps else EXIT_OK), ("COMPLETE-WITH-GAPS" if gaps else "COMPLETE")

    def _check_block_rate(self) -> None:
        st, g = self.stats, self.cfg["guards"]
        if st.blocked and st.attempts >= g["block_rate_min_attempts"] and st.blocked / st.attempts > g["max_block_rate"]:
            raise StopRun(f"safety block rate {st.blocked}/{st.attempts} = {st.blocked / st.attempts:.0%} > "
                          f"{g['max_block_rate']:.0%} (checked from attempt {g['block_rate_min_attempts']}, DR-0062)")

    def _store(self, fh, writer, r: BatchRow, i: int, sent: str, avoid: str, res: GenResult) -> None:
        p, st, g = self.plan, self.stats, self.cfg["guards"]
        notes = list(res.notes)
        try:
            w, h, fmt = measure(res.data)
        except Exception as e:
            w, h, fmt = 0, 0, ""
            notes.append(f"unreadable image: {type(e).__name__}")
        mime_fmt = res.mime.split("/")[-1].lower() if res.mime else ""
        if fmt and mime_fmt and EXT.get(fmt) != EXT.get(mime_fmt):
            notes.append(f"mime {res.mime} but bytes are {fmt}")
        ext = EXT.get(fmt) or EXT.get(mime_fmt) or "bin"
        mp = round(w * h / 1_000_000, 3)
        row = {
            "asset_id": "", "file_name": "", "shot_id": r.shot_id, "variant": r.variant, "image_index": i,
            "pilot": "yes" if r.pilot else "no", "prompt_sent": sent, "negative_prompt_sent": avoid,
            "parameters": r.parameters, "tool": self.cfg["gemini"]["tool_name"], "model": p.model,
            "model_version": res.model_version or "n/s", "aspect_ratio": r.aspect_ratio,
            "image_size_requested": p.image_size, "settings_sent": json.dumps(res.settings, sort_keys=True),
            "width": w, "height": h, "mp": mp, "mime": res.mime or "n/s", "detected_format": fmt or "n/s",
            "bytes": len(res.data), "sha256": hashlib.sha256(res.data).hexdigest(),
            "seed": r.seed if r.seed is not None else "n/a", "datetime_utc": utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
            "run_id": self.run_id, "manifest_id": p.manifest.id, "cost_estimate_usd": f"{p.price:.3f}",
            "prompt_tokens": res.usage.get("prompt", "n/s"), "candidates_tokens": res.usage.get("candidates", "n/s"),
            "thoughts_tokens": res.usage.get("thoughts", "n/s"),
            "drive_file_id": "", "post_processing": "none", "notes": "",
        }
        if st.generated <= g["min_mp_check_first_n"]:
            canary_slot = len(st.canary)
            st.canary.append(("", mp))
        else:
            canary_slot = None
        try:
            row["asset_id"] = self.counter.allocate()  # persisted before use: never reused
            st.last_asset = row["asset_id"]
            if canary_slot is not None:
                st.canary[canary_slot] = (row["asset_id"], mp)
            row["file_name"] = f"{row['asset_id']}_{slugify(r.shot_id, 'v' + r.variant, f'i{i}')}.{ext}"
            row["drive_file_id"] = self.drive.upload(
                self.folder_id, row["file_name"], res.data, res.mime,
                f"{p.manifest.id} · run {self.run_id} · {r.shot_id}/{r.variant} #{i} · provenance in Git")
        except BaseException as e:  # FND-5: whatever happens after allocation, the row is written
            if row["asset_id"]:
                failed = isinstance(e, (UnexpectedState, StopRun))
                row["drive_file_id"] = "UPLOAD-FAILED" if failed else "UNKNOWN"
                row["notes"] = "; ".join(notes + ["upload failed — image not stored" if failed
                                                  else f"interrupted during upload ({type(e).__name__}) — check Drive"])
                self._write_row(fh, writer, row)
                st.upload_failed += 1
                self._fail(r, i, "upload-failed" if failed else "upload-interrupted",
                           f"{row['asset_id']} generated but not confirmed stored ({row['drive_file_id']})")
            raise
        st.stored += 1  # FND-N5: counted only once Drive returned a file ID
        st.per_row[(r.shot_id, r.variant)][3] += 1
        if mp < p.min_mp:
            notes.append(f"below min MP {p.min_mp}")
            st.undersize.append((row["asset_id"], w, h, mp))
        row["notes"] = "; ".join(notes)
        self._write_row(fh, writer, row)
        self.log(f"  ok {row['file_name']} {w}x{h} ({mp} MP) {res.mime} → drive {row['drive_file_id']}")
        if st.generated <= g["min_mp_check_first_n"] and mp < p.min_mp:
            raise StopRun(f"under-size: {row['asset_id']} is {w}x{h} = {mp} MP < min {p.min_mp} MP "
                          f"(image {st.generated} of the first {g['min_mp_check_first_n']}; imageSize {p.image_size} likely ignored)")

    def canary_verdict(self) -> str:
        """FND-N4: result of the first-n minimum-MP check (the runner's in-run canary)."""
        st, p, n = self.stats, self.plan, self.cfg["guards"]["min_mp_check_first_n"]
        need = min(n, p.total_images)
        below = [a or "(no asset ID)" for a, mp in st.canary if mp < p.min_mp]
        ids = ", ".join(f"{a or '?'} {mp} MP" for a, mp in st.canary)
        if below:
            return f"FAIL — below min MP {p.min_mp}: {', '.join(below)} (first {n} checked: {ids})"
        if not st.canary:
            return f"NOT REACHED — no image generated (first-{n} min-MP check)"
        if len(st.canary) < need:
            return f"INCOMPLETE — {len(st.canary)} of first {need} images checked, all ≥ min MP {p.min_mp} ({ids})"
        return f"PASS — first {len(st.canary)} images ≥ min MP {p.min_mp} ({ids})"

    def pops_fields(self, outcome: str, reason: str, wf: str, ended: str) -> list[str]:
        """FND-N4: P-OPS§5 RUNLOG body fields."""
        p, st, m = self.plan, self.stats, self.plan.manifest
        planned = p.total_images
        ok = st.stored
        failed = st.blocked + (st.generated - st.stored)
        skipped = max(planned - ok - failed, 0)
        env = os.environ
        if env.get("GITHUB_ACTIONS") == "true":
            environment = (f"GitHub Actions runner {env.get('RUNNER_OS', '?')}/{env.get('RUNNER_ARCH', '?')} · "
                           f"workflow {wf}")
        else:
            environment = f"local ({sys.platform}, Python {sys.version.split()[0]})"
        environment += " · targets: Gemini API + Google Drive (production)"
        dev = []
        unfilled = planned - st.stored
        if unfilled:
            dev.append(f"{unfilled} of {planned} planned slots without a stored image")
        if st.blocked:
            dev.append(f"{st.blocked} safety block(s)")
        if st.upload_failed:
            dev.append(f"{st.upload_failed} image(s) generated but not confirmed stored (see provenance drive_file_id)")
        if st.undersize:
            dev.append(f"{len(st.undersize)} image(s) below min MP {p.min_mp}")
        if outcome not in ("COMPLETE", "COMPLETE-WITH-GAPS"):
            dev.append(f"run ended {outcome}")
        if outcome in ("COMPLETE", "COMPLETE-WITH-GAPS"):
            halted = "no"
        else:
            halted = (f"yes — {outcome}" + (f": {reason}" if reason else "")
                      + f" · state left in: Drive run folder ID {self.folder_id or 'not created'}"
                      + f" · last asset ID {st.last_asset or 'none allocated'}")
        return [
            "", "## Run (P-OPS§5)", "",
            f"- started: {self.started.strftime('%Y-%m-%dT%H:%M:%SZ')} · ended: {ended}",
            f"- environment: {environment}",
            f"- operator model: tools/ps_generate.py@{self.code_version} (deterministic script, no LLM)",
            f"- per action: provenance CSV {self.prov_path.name} is the per-action table "
            "(one row per generated image: asset ID, Drive file ID or UPLOAD-FAILED/UNKNOWN); failures below",
            f"- canary verdict: {self.canary_verdict()}",
            f"- totals: ok {ok} / failed {failed} / skipped {skipped} (of {planned} planned slots; ok = stored, "
            "failed = safety-blocked + generated-not-stored, skipped = not reached or interrupted)",
            "- deviations: " + ("; ".join(dev) if dev else "none"),
            f"- halted: {halted}",
            f"- rollback performed: no (the runner never rolls back; manifest rollback is manual: "
            f"delete Drive run folder {self.folder_id or 'n/a'}, revert the commit)",
        ]

    def write_runlog(self, outcome: str, code: int, reason: str = "") -> str:
        p, st, m = self.plan, self.stats, self.plan.manifest
        planned = p.total_images
        unfilled = planned - st.stored
        rel = m.path.relative_to(self.repo_root) if is_within(m.path, self.repo_root) else m.path
        gh = os.environ
        wf = (f"{gh.get('GITHUB_SERVER_URL', 'https://github.com')}/{gh['GITHUB_REPOSITORY']}/actions/runs/{gh['GITHUB_RUN_ID']}"
              if gh.get("GITHUB_RUN_ID") and gh.get("GITHUB_REPOSITORY") else "local")
        ended = utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
        lines = [
            f"=== RUNLOG {m.id} run {p.run_number} ===",
            f"from: OPERATOR (ps-generate runner)   to: ORCH-{self.cfg['project']}",
            f"project: {self.cfg['project']}   risk: {m.risk}",
            f"stamp: {self.cfg.get('stamp', '')}",
            f"refs: {m.id} · run id {self.run_id} · prompt batch {m.batch_rel} (r{m.batch_revision}) · workflow {wf}",
            f"outcome: {outcome}" + (f" — {reason}" if reason else "") + f" · exit code {code}",
            f"planned: {planned}",
            f"generated: {st.generated}",  # paid images; read by prior_runs (FND-6, FND-N5)
            f"stored: {st.stored}",
            "",
            f"- manifest: {rel} · checksum {m.checksum_declared} · gate {m.gate}",
            f"- {m.approvals_line}",
            f"- prompt batch sha256 {p.batch_sha256}",
            f"- model: {p.model} · imageSize {p.image_size} · min MP {p.min_mp} · tool {self.cfg['gemini']['tool_name']}",
            f"- drive {self.cfg['drive']['generated_subfolder']} folder ID: {self.gen_folder_id or 'not resolved'}"
            + (f" ({self.gen_folder_how})" if self.gen_folder_how else ""),
            f"- drive run folder: {self.cfg['drive']['generated_subfolder']}/{self.run_id} · ID {self.folder_id or 'not created'}",
            f"- provenance: {self.prov_path.name}",
            *self.pops_fields(outcome, reason, wf, ended),
            "", "## Counts (RS-PS-04§3.1)", "",
            "| planned | generated | unfilled | API calls | safety blocks | API errors | no-image responses | cost estimate USD | cost cap USD | stored |",
            "|---|---|---|---|---|---|---|---|---|---|",
            f"| {planned} | {st.generated} | {unfilled} | {st.attempts} | {st.blocked} | {st.errors} | {st.noimage} | {st.spent:.3f} | {m.cost_cap:.2f} | {st.stored} |",
            "", "generated = images returned by Gemini (paid) · stored = images uploaded to Drive · unfilled = planned − stored (FND-N5).",
            "", f"Tokens (usageMetadata, all calls): prompt {st.tokens['prompt']} · candidates {st.tokens['candidates']} · "
            f"thoughts {st.tokens['thoughts']} · total {st.tokens['total']}",
            "", "Cost estimate = F-0044 per-image price × every billed call (HTTP 200 responses and client timeouts); "
            f"guard applies a {self.cfg['guards']['cost_safety_margin']:.0%} safety margin. Thinking tokens are priced "
            "separately by Google — reconcile with the billing console.",
            "", "## Per row", "", "| shot ID | variant | planned | generated | blocked | stored |", "|---|---|---|---|---|---|",
        ]
        for r in p.rows:
            pl, gen, bl, sto = st.per_row.get((r.shot_id, r.variant), [r.image_count, 0, 0, 0])
            lines.append(f"| {r.shot_id} | {r.variant} | {pl} | {gen} | {bl} | {sto} |")
        lines += ["", "## Failures", ""]
        if st.failures:
            lines += ["| shot ID | variant | image # | call # | kind | detail |", "|---|---|---|---|---|---|"]
            lines += [f"| {a} | {b} | {c} | {d} | {e} | {f_.replace('|', '/')} |" for a, b, c, d, e, f_ in st.failures]
        else:
            lines.append("none")
        if st.undersize:
            lines += ["", "## Below minimum MP", ""] + [f"- {a}: {w}x{h} = {mp} MP" for a, w, h, mp in st.undersize]
        lines += ["", "=== END RUNLOG ===", ""]
        text = self.log.redact("\n".join(lines))
        self.runlog_path.write_text(text, encoding="utf-8")
        step = os.environ.get("GITHUB_STEP_SUMMARY")
        if step:
            with open(step, "a", encoding="utf-8") as fh:
                fh.write(text + "\n")
        return text


# ---------------------------------------------------------------- main
def _sigterm(signum, frame):  # let finally-blocks write the RUNLOG on cancellation
    raise SystemExit(EXIT_UNEXPECTED)


def read_secrets(cfg: dict, env: dict, redact: Redactor) -> tuple[dict, list[str]]:
    """Strip secret values; refuse missing ones and any with internal whitespace (FND-5b).
    Raw and stripped forms are registered with the redactor before anything else happens."""
    names = (cfg["gemini"]["api_key_env"], cfg["drive"]["client_id_env"],
             cfg["drive"]["client_secret_env"], cfg["drive"]["refresh_token_env"])
    vals, problems = {}, []
    for n in names:
        raw = env.get(n) or ""
        redact.add(raw)
        v = raw.strip()
        if not v:
            problems.append(f"{n} not set")
        elif re.search(r"\s", v):
            problems.append(f"{n} contains whitespace inside the value")
        vals[n] = v
    return vals, problems


def main(argv: list[str] | None = None, *, session=None, env: dict | None = None,
         repo_root: Path | None = None, config: dict | None = None, sleep: Callable = time.sleep,
         now: dt.datetime | None = None, clock: Callable = time.monotonic) -> int:
    ap = argparse.ArgumentParser(description="PS-MAIN Gemini generation runner (RS-PS-04)")
    ap.add_argument("manifest", help="repository-relative path to the manifest")
    ap.add_argument("--dry-run", action="store_true", help="validate and print the plan; no network calls")
    ap.add_argument("--strict", action="store_true", help="with --dry-run: apply every real-run check (CI preflight)")
    ap.add_argument("--config", help="config JSON (default tools/config/ps-generate.json)")
    args = ap.parse_args(argv)

    env = dict(os.environ) if env is None else env
    repo_root = (repo_root or REPO_ROOT).resolve()
    cfg = config or load_config(Path(args.config) if args.config else None)
    redact = Redactor()
    secrets, secret_problems = read_secrets(cfg, env, redact)
    log = Log(redact)

    try:
        mpath = resolve_in_repo(repo_root, args.manifest)
    except Refusal as e:
        log(f"REFUSED: {e}")
        return EXIT_REFUSED
    if not mpath.is_file():
        log(f"REFUSED: manifest not found: {args.manifest}")
        return EXIT_REFUSED

    now = now or utcnow()
    strict = args.strict or not args.dry_run
    plan = build_plan(mpath, cfg, repo_root, strict=strict, now=now)
    run_id = f"{plan.manifest.id or 'UNKNOWN'}-run{plan.run_number}-{now.strftime('%Y%m%dT%H%M%SZ')}"
    counter = AssetCounter(resolve_in_repo(repo_root, cfg["paths"]["counter"]), cfg["project"],
                           scan_globs=cfg["paths"]["id_scan_globs"], root=repo_root)
    print_plan(plan, cfg, counter, run_id, log, dry=args.dry_run, strict=strict)
    if args.dry_run:
        return EXIT_OK if plan.ok else EXIT_REFUSED
    if not plan.ok:
        return EXIT_REFUSED
    if secret_problems:
        log("REFUSED: " + "; ".join(secret_problems))
        return EXIT_REFUSED

    if session is None:
        import requests
        session = requests.Session()
    gemini = GeminiClient(session, cfg, secrets[cfg["gemini"]["api_key_env"]], redact)
    drive = DriveClient(session, cfg, secrets[cfg["drive"]["client_id_env"]], secrets[cfg["drive"]["client_secret_env"]],
                        secrets[cfg["drive"]["refresh_token_env"]], redact, sleep=sleep, clock=clock)
    runner = Runner(plan, cfg, repo_root, run_id, gemini, drive, counter, log, sleep=sleep)
    old = signal.signal(signal.SIGTERM, _sigterm) if hasattr(signal, "SIGTERM") else None
    code, outcome, reason = EXIT_UNEXPECTED, "FAILED", ""
    try:
        code, outcome = runner.run()
    except StopRun as e:
        code, outcome, reason = EXIT_STOPPED, "STOPPED", str(e)
    except UnexpectedState as e:
        code, outcome, reason = EXIT_UNEXPECTED, "HALTED", str(e)
    except (SystemExit, KeyboardInterrupt) as e:
        code, outcome, reason = EXIT_UNEXPECTED, "CANCELLED", f"{type(e).__name__} (SIGTERM/SIGINT) received"
    except Exception as e:  # never leak a traceback that might include headers
        code, outcome, reason = EXIT_UNEXPECTED, "HALTED", f"internal error {type(e).__name__}: {e}"
    finally:
        if old is not None:
            signal.signal(signal.SIGTERM, old)
        log(runner.write_runlog(outcome, code, redact(reason)))
    if reason:
        log(f"{outcome}: {reason}")
    return code


if __name__ == "__main__":
    sys.exit(main())
