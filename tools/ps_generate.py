#!/usr/bin/env python3
"""ps_generate.py — Gemini generation runner for PS-MAIN (RS-PS-04, PS-MAIN-T-0012).

Turns an APPROVED R1 Action Manifest (RS-CORE-08§4) plus an RS-PS-03 prompt-batch CSV
into Gemini images uploaded to Google Drive `01-generated/<run-id>/`, and writes a
provenance CSV + run summary to projects/PS-MAIN/runs/ (text only; images never touch Git).

Usage
  python3 tools/ps_generate.py --dry-run projects/PS-MAIN/manifests/PS-MAIN-M-0001.md
  python3 tools/ps_generate.py projects/PS-MAIN/manifests/PS-MAIN-M-0001.md     # Operator, in CI

Exit codes
  0 complete (every planned image generated)   1 finished with unfilled slots (safety blocks)
  2 refused (manifest/CSV/plan validation)      3 stopped by a guard (cost cap, errors, block rate, under-size)
  4 unexpected state (Drive failure, internal error)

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
import sys
import time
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
    "manifest_id", "cost_estimate_usd", "drive_file_id", "post_processing", "notes",
]

BATCH_COLUMNS = ["shot_id", "variant", "prompt", "negative_prompt", "parameters",
                 "aspect_ratio", "image_count", "pilot_flag"]


class Refusal(Exception):
    """Validation failed: nothing was called (exit 2)."""


class StopRun(Exception):
    """A guard tripped mid-run (exit 3)."""


class UnexpectedState(Exception):
    """Drive or other unexpected failure (exit 4, L5§4.2)."""


# ---------------------------------------------------------------- secrets / logging
class Redactor:
    """Removes secret values and secret-looking patterns from any text before it is shown."""

    PATTERNS = [
        (re.compile(r"(?i)([?&](?:key|api_key|access_token|refresh_token|client_secret|code)=)[^&\s\"']+"), r"\1[REDACTED]"),
        (re.compile(r"(?i)(x-goog-api-key[\"']?\s*[:=]\s*[\"']?)[^\"'\s,}]+"), r"\1[REDACTED]"),
        (re.compile(r"(?i)([\"']?(?:access_token|refresh_token|client_secret|id_token|api_key)[\"']?\s*[:=]\s*[\"']?)[^\"'\s,}&]+"), r"\1[REDACTED]"),
        (re.compile(r"(?i)(Bearer\s+)[A-Za-z0-9._\-~+/=]+"), r"\1[REDACTED]"),
        (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "[REDACTED]"),
    ]

    def __init__(self) -> None:
        self._secrets: set[str] = set()

    def add(self, value: str | None) -> None:
        if value and len(value) >= 4:
            self._secrets.add(value)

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


# ---------------------------------------------------------------- manifest
@dataclass
class Manifest:
    path: Path
    text: str
    id: str = ""
    risk: str = ""
    gate: str = ""
    approvals_line: str = ""
    approved: bool = False
    checksum_declared: str = ""
    checksum_computed: str = ""
    batch_rel: str = ""
    batch_revision: int | None = None
    cost_cap: float | None = None
    min_mp: float | None = None
    model: str | None = None
    image_size: str | None = None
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


def parse_manifest(path: Path) -> Manifest:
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
    m.gate = _single(r"\bgate:\s*([A-Z]+)", body_wo_approvals, "gate", m.problems, 0) or ""
    appr = [l for l in lines if l.strip().lower().startswith("approvals:")]
    if len(appr) != 1:
        m.problems.append(f"expected exactly one 'approvals:' line, found {len(appr)}")
    else:
        m.approvals_line = appr[0].strip()
        val = m.approvals_line.split(":", 1)[1]
        m.approved = bool(re.search(r"\bAPPROVED\b", val)) and not re.search(r"\bNOT\s+APPROVED\b", val, re.I)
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
    return m


def approval_time(line: str) -> dt.datetime | None:
    """First ISO date[-time] on the approvals line, as UTC. A date without a time counts as 00:00 UTC
    (the earliest reading, so the 72 h window is never overstated)."""
    mm = re.search(r"(\d{4}-\d{2}-\d{2})(?:[T ](\d{2}):(\d{2})(?::(\d{2}))?Z?)?", line or "")
    if not mm:
        return None
    try:
        d = dt.datetime.strptime(mm.group(1), "%Y-%m-%d")
        if mm.group(2):
            d = d.replace(hour=int(mm.group(2)), minute=int(mm.group(3)), second=int(mm.group(4) or 0))
    except ValueError:
        return None
    return d.replace(tzinfo=dt.timezone.utc)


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


# ---------------------------------------------------------------- asset counter
ASSET_RX_TMPL = r"{prj}-A-(\d{{4}})"


class AssetCounter:
    """Allocates <PRJ>-A-<nnnn> numbers. The counter file holds the last number allocated.
    The next number is above both the counter and every <PRJ>-A-nnnn already mentioned in the
    scanned folders, so a number is never reused (DL-PS-1§6.3). Each allocation is persisted
    before the number is used."""

    def __init__(self, path: Path, project: str, scan_dirs: list[Path]) -> None:
        self.path = path
        self.project = project
        self.scan_dirs = scan_dirs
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
        for d in self.scan_dirs:
            if not d.exists():
                continue
            for p in d.rglob("*"):
                if not p.is_file() or p.suffix.lower() not in (".md", ".csv", ".txt", ".json", ".yml", ".yaml"):
                    continue
                for mm in self.rx.finditer(p.name + "\n" + p.read_text(encoding="utf-8", errors="ignore")):
                    best = max(best, int(mm.group(1)))
        self._repo_max = best
        return best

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
    checks: list[tuple[str, bool, str]]
    warnings: list[str]

    @property
    def ok(self) -> bool:
        return all(ok for _, ok, _ in self.checks)


def build_plan(manifest_path: Path, cfg: dict, repo_root: Path, real_run: bool) -> Plan:
    checks: list[tuple[str, bool, str]] = []
    warnings: list[str] = []
    m = parse_manifest(manifest_path)
    checks.append(("manifest well-formed", not m.problems, "; ".join(m.problems) or "ok"))
    prj = cfg["project"]
    checks.append(("manifest project", m.id.startswith(prj + "-M-"), m.id or "no id"))
    if real_run:
        mdir = resolve_in_repo(repo_root, cfg["paths"]["manifests_dir"])
        inside = is_within(manifest_path, mdir) and manifest_path.name.startswith(m.id or "\0")
        checks.append(("manifest filed in " + cfg["paths"]["manifests_dir"], inside and not m.id.endswith("-M-0000"),
                       str(manifest_path)))
    checks.append(("approvals: APPROVED (L5§3)", m.approved, m.approvals_line or "missing"))
    if m.approved:
        when = approval_time(m.approvals_line)
        if when is None:
            warnings.append("approval date not stated in 'approvals:' — L5§3.4 72 h expiry not checked")
        else:
            age_h = (utcnow() - when).total_seconds() / 3600
            checks.append(("approval not expired (L5§3.4, 72 h)", age_h <= 72,
                           f"approved {when.strftime('%Y-%m-%dT%H:%MZ')}, {age_h:.1f} h ago"))
    checks.append(("risk R1 (RS-PS-04§1.1, L5§3.1)", m.risk == "R1", m.risk or "missing"))
    cks_ok = bool(m.checksum_declared) and m.checksum_declared == m.checksum_computed
    checks.append(("checksum matches (RS-CORE-08§3.6)", cks_ok,
                   "ok" if cks_ok else f"declared {m.checksum_declared or 'none'} vs computed {m.checksum_computed}"))
    checks.append(("cost cap USD set (DR-0007)", m.cost_cap is not None and m.cost_cap > 0,
                   f"{m.cost_cap}" if m.cost_cap is not None else "missing 'cost cap USD <n>' in extra stop conditions"))

    g = cfg["gemini"]
    model = m.model or g["default_model"]
    size = m.image_size or g["default_image_size"]
    if not m.model:
        warnings.append(f"model not set in manifest; default {model} used")
    if not m.image_size:
        warnings.append(f"imageSize not set in manifest; default {size} used")
    prices = cfg["prices_usd_per_image"]
    checks.append(("model allowed", model in prices and model in g["aspect_ratios"], model))
    checks.append(("imageSize allowed", size in g["image_sizes"], size))
    price = prices.get(model, {}).get(size) if isinstance(prices.get(model), dict) else None
    checks.append(("price known (F-0044)", price is not None, f"USD {price}/image" if price is not None else f"no price for {model} {size}"))
    exp = prices.get("_expires")
    if exp and utcnow().date().isoformat() > exp:
        warnings.append(f"price fact expired on {exp} (L6§5.3): estimate flagged")
    min_mp = m.min_mp if m.min_mp is not None else cfg["guards"]["default_min_mp"]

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
            if real_run and exists:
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
    if m.cost_cap is not None and price is not None:
        checks.append(("estimate within cost cap", estimate <= m.cost_cap + 1e-9,
                       f"USD {estimate:.3f} for {total} images vs cap USD {m.cost_cap:.2f}"))
    return Plan(m, rows, model, size, min_mp, price, total, estimate, batch_path, batch_sha, checks, warnings)


def print_plan(plan: Plan, cfg: dict, counter: AssetCounter, run_id: str, log: Callable, dry: bool) -> None:
    m = plan.manifest
    log(("DRY RUN — no network calls" if dry else "PLAN") + f" · run {run_id}")
    shown = m.path.relative_to(REPO_ROOT) if is_within(m.path, REPO_ROOT) else m.path
    log(f"manifest: {shown} · id {m.id or '?'} · risk {m.risk or '?'} · gate {m.gate or '?'}")
    log(f"prompt batch: {m.batch_rel or '?'} · revision r{m.batch_revision} · sha256 {plan.batch_sha256[:16] or '?'}…")
    log(f"model: {plan.model} · imageSize {plan.image_size} · min MP {plan.min_mp} (first {cfg['guards']['min_mp_check_first_n']} images)")
    price = f"USD {plan.price:.3f}" if plan.price is not None else "unknown"
    cap = f"USD {m.cost_cap:.2f}" if m.cost_cap is not None else "missing"
    log(f"rows: {len(plan.rows)} · images planned: {plan.total_images} · price/image {price} · "
        f"estimated cost USD {plan.estimate:.3f} · cost cap {cap}")
    d = cfg["drive"]
    log(f"drive path: media folder {d['media_folder_id']} / {d['generated_subfolder']} / {run_id}/ "
        f"({'planned — not created in dry run' if dry else 'created at preflight'})")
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
    kind: str  # image | blocked | noimage | error
    billed: bool = False
    data: bytes = b""
    mime: str = ""
    model_version: str = ""
    detail: str = ""
    settings: dict = field(default_factory=dict)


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
        except Exception as e:  # network-level failure
            return GenResult("error", detail=self.redact(f"{type(e).__name__}: {e}"), settings=gen_cfg)
        if resp.status_code != 200:
            return GenResult("error", detail=self.redact(f"HTTP {resp.status_code}: {resp.text[:300]}"), settings=gen_cfg)
        try:
            payload = resp.json()
        except Exception:
            return GenResult("error", detail="HTTP 200 with a non-JSON body", settings=gen_cfg)
        version = str(payload.get("modelVersion") or "")
        block = (payload.get("promptFeedback") or {}).get("blockReason")
        cands = payload.get("candidates") or []
        finish = (cands[0].get("finishReason") if cands else "") or ""
        if block or finish in self.cfg["safety_finish_reasons"]:
            return GenResult("blocked", billed=True, model_version=version, settings=gen_cfg,
                             detail=f"blockReason={block or '-'} finishReason={finish or '-'}")
        for part in ((cands[0].get("content") or {}).get("parts") or []) if cands else []:
            inline = part.get("inlineData") or part.get("inline_data")
            if inline and inline.get("data"):
                try:
                    data = base64.b64decode(inline["data"], validate=True)
                except Exception:
                    return GenResult("error", billed=True, detail="image data is not valid base64", settings=gen_cfg)
                return GenResult("image", billed=True, data=data, settings=gen_cfg, model_version=version,
                                 mime=str(inline.get("mimeType") or inline.get("mime_type") or ""))
        return GenResult("noimage", billed=True, model_version=version, settings=gen_cfg,
                         detail=f"no image part (finishReason={finish or '-'})")


# ---------------------------------------------------------------- Drive
class DriveClient:
    FOLDER = "application/vnd.google-apps.folder"

    def __init__(self, session, cfg: dict, client_id: str, client_secret: str, refresh_token: str,
                 redact: Redactor, sleep: Callable = time.sleep) -> None:
        self.s, self.cfg, self.redact, self.sleep = session, cfg["drive"], redact, sleep
        self._cid, self._csec, self._rt = client_id, client_secret, refresh_token
        self._token = ""

    def _call(self, method: str, url: str, what: str, **kw):
        last = ""
        for attempt in range(self.cfg["max_retries"] + 1):
            try:
                resp = getattr(self.s, method)(url, timeout=self.cfg["timeout_s"], **kw)
            except Exception as e:
                last = self.redact(f"{type(e).__name__}: {e}")
            else:
                if resp.status_code < 300:
                    return resp
                last = self.redact(f"HTTP {resp.status_code}: {resp.text[:300]}")
                if resp.status_code not in (429, 500, 502, 503, 504):
                    break
            if attempt < self.cfg["max_retries"]:
                self.sleep(2 ** (attempt + 1))
        raise UnexpectedState(f"Drive {what} failed: {last}")

    def _auth(self) -> dict:
        return {"Authorization": f"Bearer {self._token}"}

    def refresh(self) -> None:
        resp = self._call("post", self.cfg["token_url"], "token refresh", data={
            "client_id": self._cid, "client_secret": self._csec,
            "refresh_token": self._rt, "grant_type": "refresh_token"})
        tok = (resp.json() or {}).get("access_token", "")
        if not tok:
            raise UnexpectedState("Drive token refresh returned no access token")
        self._token = tok
        self.redact.add(tok)

    def find_child_folder(self, parent: str, name: str) -> str:
        q = f"'{parent}' in parents and name = '{name}' and mimeType = '{self.FOLDER}' and trashed = false"
        resp = self._call("get", self.cfg["api_base"] + "/files", "folder lookup", headers=self._auth(), params={
            "q": q, "fields": "files(id,name)", "supportsAllDrives": "true", "includeItemsFromAllDrives": "true"})
        files = (resp.json() or {}).get("files", [])
        if len(files) != 1:
            raise UnexpectedState(f"expected exactly one '{name}' folder in {parent}, found {len(files)}")
        return files[0]["id"]

    def create_folder(self, parent: str, name: str) -> str:
        resp = self._call("post", self.cfg["api_base"] + "/files", "folder create", headers=self._auth(),
                          params={"supportsAllDrives": "true", "fields": "id"},
                          json={"name": name, "mimeType": self.FOLDER, "parents": [parent]})
        return resp.json()["id"]

    def upload(self, parent: str, name: str, data: bytes, mime: str, description: str) -> str:
        init = self._call("post", self.cfg["upload_base"] + "/files", "upload init",
                          headers={**self._auth(), "X-Upload-Content-Type": mime or "application/octet-stream",
                                   "X-Upload-Content-Length": str(len(data))},
                          params={"uploadType": "resumable", "supportsAllDrives": "true", "fields": "id"},
                          json={"name": name, "parents": [parent], "description": description})
        loc = init.headers.get("Location") or init.headers.get("location")
        if not loc:
            raise UnexpectedState("Drive upload init returned no session URL")
        resp = self._call("put", loc, "upload", headers={**self._auth(), "Content-Type": mime or "application/octet-stream"},
                          data=data)
        fid = (resp.json() or {}).get("id")
        if not fid:
            raise UnexpectedState("Drive upload returned no file id")
        return fid


# ---------------------------------------------------------------- run
def measure(data: bytes) -> tuple[int, int, str]:
    from PIL import Image  # imported lazily so --dry-run needs no Pillow
    with Image.open(io.BytesIO(data)) as im:  # read only; bytes are saved exactly as returned
        return im.width, im.height, (im.format or "").lower()


EXT = {"png": "png", "jpeg": "jpg", "jpg": "jpg", "webp": "webp"}


@dataclass
class Stats:
    attempts: int = 0
    generated: int = 0
    blocked: int = 0
    errors: int = 0
    noimage: int = 0
    spent: float = 0.0
    consecutive_errors: int = 0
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
        stem = f"{plan.manifest.id}__run-{run_id.rsplit('-', 1)[-1]}"
        self.prov_path = runs / f"{stem}-provenance__r1.csv"
        self.summary_path = runs / f"{stem}-summary__r1.md"
        self.folder_id = ""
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
        with self.prov_path.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=PROVENANCE_COLUMNS)
            writer.writeheader()
            fh.flush()
            # preflight: Drive auth + folders before spending anything (L5§4.1)
            self.drive.refresh()
            gen_folder = self.drive.find_child_folder(self.cfg["drive"]["media_folder_id"], self.cfg["drive"]["generated_subfolder"])
            self.folder_id = self.drive.create_folder(gen_folder, self.run_id)
            self.log(f"drive: created {self.cfg['drive']['generated_subfolder']}/{self.run_id} ({self.folder_id})")
            for r in p.rows:
                key = (r.shot_id, r.variant)
                st.per_row[key] = [r.image_count, 0, 0]  # planned, generated, blocked
                sent, avoid = build_prompt(r.prompt, r.negative_prompt)  # fixed for the run (RS-PS-04§2.2)
                for i in range(1, r.image_count + 1):
                    while True:
                        if st.spent + p.price > cap + 1e-9:
                            raise StopRun(f"cost cap: next image (USD {p.price:.3f}) would exceed cap USD {cap:.2f} "
                                          f"(spent estimate USD {st.spent:.3f})")
                        st.attempts += 1
                        res = self.gemini.generate(p.model, sent, r.aspect_ratio, p.image_size, r.seed)
                        if res.billed:
                            st.spent = round(st.spent + p.price, 6)
                        if res.kind == "image":
                            st.consecutive_errors = 0
                            self._store(fh, writer, r, i, sent, avoid, res)
                            st.per_row[key][1] += 1
                            break
                        if res.kind == "blocked":
                            st.blocked += 1
                            st.per_row[key][2] += 1
                            self._fail(r, i, "safety-block", res.detail)
                            if st.blocked / st.attempts > g["max_block_rate"]:
                                raise StopRun(f"safety block rate {st.blocked}/{st.attempts} = "
                                              f"{st.blocked / st.attempts:.0%} > {g['max_block_rate']:.0%}")
                            break  # prompts are never edited mid-run; the slot stays unfilled
                        if res.kind == "noimage":
                            st.noimage += 1
                        else:
                            st.errors += 1
                        st.consecutive_errors += 1
                        self._fail(r, i, res.kind, res.detail)
                        if st.consecutive_errors >= g["max_consecutive_errors"]:
                            raise StopRun(f"{st.consecutive_errors} consecutive API errors")
                        back = g["retry_backoff_s"]
                        self.sleep(back[min(st.consecutive_errors - 1, len(back) - 1)])
        gaps = sum(v[0] - v[1] for v in st.per_row.values())
        return (EXIT_GAPS if gaps else EXIT_OK), ("COMPLETE-WITH-GAPS" if gaps else "COMPLETE")

    def _store(self, fh, writer, r: BatchRow, i: int, sent: str, avoid: str, res: GenResult) -> None:
        p, st, g = self.plan, self.stats, self.cfg["guards"]
        notes = []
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
        asset = self.counter.allocate()  # persisted before use: never reused
        name = f"{asset}_{slugify(r.shot_id, 'v' + r.variant, f'i{i}')}.{ext}"
        now = utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
        st.generated += 1
        row = {
            "asset_id": asset, "file_name": name, "shot_id": r.shot_id, "variant": r.variant, "image_index": i,
            "pilot": "yes" if r.pilot else "no", "prompt_sent": sent, "negative_prompt_sent": avoid,
            "parameters": r.parameters, "tool": self.cfg["gemini"]["tool_name"], "model": p.model,
            "model_version": res.model_version or "n/s", "aspect_ratio": r.aspect_ratio,
            "image_size_requested": p.image_size, "settings_sent": json.dumps(res.settings, sort_keys=True),
            "width": w, "height": h, "mp": mp, "mime": res.mime or "n/s", "detected_format": fmt or "n/s",
            "bytes": len(res.data), "sha256": hashlib.sha256(res.data).hexdigest(),
            "seed": r.seed if r.seed is not None else "n/a", "datetime_utc": now, "run_id": self.run_id,
            "manifest_id": p.manifest.id, "cost_estimate_usd": f"{p.price:.3f}", "drive_file_id": "",
            "post_processing": "none", "notes": "",
        }
        try:
            row["drive_file_id"] = self.drive.upload(
                self.folder_id, name, res.data, res.mime,
                f"{p.manifest.id} · run {self.run_id} · {r.shot_id}/{r.variant} #{i} · provenance in Git")
        except UnexpectedState:
            row["drive_file_id"] = "UPLOAD-FAILED"
            row["notes"] = "; ".join(notes + ["upload failed — image not stored"])
            self._write_row(fh, writer, row)
            raise
        if mp < p.min_mp:
            notes.append(f"below min MP {p.min_mp}")
            st.undersize.append((asset, w, h, mp))
        row["notes"] = "; ".join(notes)
        self._write_row(fh, writer, row)
        self.log(f"  ok {name} {w}x{h} ({mp} MP) {res.mime} → drive {row['drive_file_id']}")
        if st.generated <= g["min_mp_check_first_n"] and mp < p.min_mp:
            raise StopRun(f"under-size: {asset} is {w}x{h} = {mp} MP < min {p.min_mp} MP "
                          f"(image {st.generated} of the first {g['min_mp_check_first_n']}; imageSize {p.image_size} likely ignored)")

    def write_summary(self, outcome: str, code: int, reason: str = "") -> str:
        p, st, m = self.plan, self.stats, self.plan.manifest
        planned = p.total_images
        unfilled = planned - st.generated
        lines = [
            f"# Run summary — {self.run_id}", "",
            f"- manifest: {m.id} ({m.path.relative_to(self.repo_root) if is_within(m.path, self.repo_root) else m.path}) · checksum {m.checksum_declared}",
            f"- approvals: {m.approvals_line}",
            f"- prompt batch: {m.batch_rel} (r{m.batch_revision}) · sha256 {p.batch_sha256}",
            f"- model: {p.model} · imageSize {p.image_size} · min MP {p.min_mp} · tool {self.cfg['gemini']['tool_name']}",
            f"- started: {self.started.strftime('%Y-%m-%dT%H:%M:%SZ')} · ended: {utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')}",
            f"- outcome: **{outcome}**" + (f" — {reason}" if reason else "") + f" · exit code {code}",
            f"- drive folder: {self.cfg['drive']['generated_subfolder']}/{self.run_id} ({self.folder_id or 'not created'})",
            f"- provenance: {self.prov_path.name}",
        ]
        gh = os.environ
        if gh.get("GITHUB_RUN_ID") and gh.get("GITHUB_REPOSITORY"):
            lines.append(f"- workflow run: {gh.get('GITHUB_SERVER_URL', 'https://github.com')}/{gh['GITHUB_REPOSITORY']}/actions/runs/{gh['GITHUB_RUN_ID']}")
        lines += [
            "", "## Counts (RS-PS-04§3.1)", "",
            "| planned | generated | unfilled | API calls | safety blocks | API errors | no-image responses | cost estimate USD | cost cap USD |",
            "|---|---|---|---|---|---|---|---|---|",
            f"| {planned} | {st.generated} | {unfilled} | {st.attempts} | {st.blocked} | {st.errors} | {st.noimage} | {st.spent:.3f} | {m.cost_cap:.2f} |",
            "", "Cost estimate = F-0044 per-image price × every HTTP 200 response (images, blocks, no-image); "
            "thinking tokens and HTTP errors are not included — reconcile with the Google billing console.",
            "", "## Per row", "", "| shot ID | variant | planned | generated | blocked |", "|---|---|---|---|---|",
        ]
        for r in p.rows:
            pl, gen, bl = st.per_row.get((r.shot_id, r.variant), [r.image_count, 0, 0])
            lines.append(f"| {r.shot_id} | {r.variant} | {pl} | {gen} | {bl} |")
        lines += ["", "## Failures", ""]
        if st.failures:
            lines += ["| shot ID | variant | image # | call # | kind | detail |", "|---|---|---|---|---|---|"]
            lines += [f"| {a} | {b} | {c} | {d} | {e} | {f_.replace('|', '/')} |" for a, b, c, d, e, f_ in st.failures]
        else:
            lines.append("none")
        if st.undersize:
            lines += ["", "## Below minimum MP", ""] + [f"- {a}: {w}x{h} = {mp} MP" for a, w, h, mp in st.undersize]
        lines.append("")
        text = self.log.redact("\n".join(lines))
        self.summary_path.write_text(text, encoding="utf-8")
        step = os.environ.get("GITHUB_STEP_SUMMARY")
        if step:
            with open(step, "a", encoding="utf-8") as fh:
                fh.write(text + "\n")
        return text


# ---------------------------------------------------------------- main
def _sigterm(signum, frame):  # let finally-blocks write the summary on cancellation
    raise SystemExit(EXIT_UNEXPECTED)


def main(argv: list[str] | None = None, *, session=None, env: dict | None = None,
         repo_root: Path | None = None, config: dict | None = None, sleep: Callable = time.sleep,
         now: dt.datetime | None = None) -> int:
    ap = argparse.ArgumentParser(description="PS-MAIN Gemini generation runner (RS-PS-04)")
    ap.add_argument("manifest", help="repository-relative path to the manifest")
    ap.add_argument("--dry-run", action="store_true", help="validate and print the plan; no network calls")
    ap.add_argument("--config", help="config JSON (default tools/config/ps-generate.json)")
    args = ap.parse_args(argv)

    env = dict(os.environ) if env is None else env
    repo_root = (repo_root or REPO_ROOT).resolve()
    cfg = config or load_config(Path(args.config) if args.config else None)
    redact = Redactor()
    for name in (cfg["gemini"]["api_key_env"], cfg["drive"]["client_id_env"],
                 cfg["drive"]["client_secret_env"], cfg["drive"]["refresh_token_env"]):
        redact.add(env.get(name))
    log = Log(redact)

    try:
        mpath = resolve_in_repo(repo_root, args.manifest)
    except Refusal as e:
        log(f"REFUSED: {e}")
        return EXIT_REFUSED
    if not mpath.is_file():
        log(f"REFUSED: manifest not found: {args.manifest}")
        return EXIT_REFUSED

    plan = build_plan(mpath, cfg, repo_root, real_run=not args.dry_run)
    stamp = (now or utcnow()).strftime("%Y%m%dT%H%M%SZ")
    run_id = f"{plan.manifest.id or 'UNKNOWN'}-{stamp}"
    counter = AssetCounter(resolve_in_repo(repo_root, cfg["paths"]["counter"]), cfg["project"],
                           [resolve_in_repo(repo_root, d) for d in cfg["paths"]["id_scan_dirs"]])
    print_plan(plan, cfg, counter, run_id, log, dry=args.dry_run)
    if args.dry_run:
        return EXIT_OK if plan.ok else EXIT_REFUSED
    if not plan.ok:
        return EXIT_REFUSED

    missing = [n for n in (cfg["gemini"]["api_key_env"], cfg["drive"]["client_id_env"],
                           cfg["drive"]["client_secret_env"], cfg["drive"]["refresh_token_env"]) if not env.get(n)]
    if missing:
        log(f"REFUSED: environment variables not set: {', '.join(missing)}")
        return EXIT_REFUSED

    if session is None:
        import requests
        session = requests.Session()
    gemini = GeminiClient(session, cfg, env[cfg["gemini"]["api_key_env"]], redact)
    drive = DriveClient(session, cfg, env[cfg["drive"]["client_id_env"]], env[cfg["drive"]["client_secret_env"]],
                        env[cfg["drive"]["refresh_token_env"]], redact, sleep=sleep)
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
        log(runner.write_summary(outcome, code, redact(reason)))
    if reason:
        log(f"{outcome}: {reason}")
    return code


if __name__ == "__main__":
    sys.exit(main())
