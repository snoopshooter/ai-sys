#!/usr/bin/env python3
"""fetch_drive_review.py — download queued Drive run folders for image audits (PS-MAIN-T-0017 r2).

Reads tools/state/codex-review-queue.txt (one run-folder name per line, '#' comments allowed),
finds each folder under the app-created 01-generated folder (drive.generated_folder_id in
tools/config/ps-generate.json, DR-0060/DR-0075), downloads every JPEG/PNG to
_review/<run-folder>/ with its original name, verifies sha256 against the provenance CSVs in
projects/PS-MAIN/runs/ when a row exists (else Drive's md5Checksum), and writes review copies to
_review/<run-folder>/crops/:
  <stem>__view.jpg            whole image, long side 1600 px (never upscaled)
  <stem>__q1..q4.jpg          quadrants (q1 top-left, q2 top-right, q3 bottom-left, q4 bottom-right),
                              long side <= 1600 px
Crops honour the EXIF orientation and composite any transparency onto white.
_review/ is git-ignored; images never enter Git (DR-0080).

Hash mismatch: the downloaded bytes are not saved; any earlier local copy of that file and its
crops are moved to _review/<run-folder>/_rejected/ (crops to _rejected/crops/), so only verified
images stay in the review folder.

Folder-level problems (the run folder is missing; more than one folder with that name exists
under 01-generated; a Drive file name is unsafe; two images share a stem or a name) skip that
whole run folder — nothing in it is downloaded — and the remaining queued folders are still
processed. Duplicate folders are never guessed between: resolve them on Drive first.

Every run (including refusals and failures) writes a redacted status file _review/FETCH_STATUS.txt
(timestamps, exit code, folders, files verified / skipped / rejected / missing).

Drive access is strictly read-only: the only HTTP calls are GET files.list / files.get
(metadata or alt=media) on https://www.googleapis.com/drive/v3, plus the OAuth token refresh POST
to https://oauth2.googleapis.com/token. Both URLs are pinned in code; a config that names other
URLs is refused. Any other method or URL is refused before it is sent (ReadOnlyViolation).

Idempotent: a file already on disk whose hash matches (provenance sha256, else Drive md5Checksum,
else size) is not downloaded again; existing crops are kept.

Usage
  python3 tools/fetch_drive_review.py [--queue FILE] [--out DIR] [--config FILE]

Environment (secrets, never printed): GDRIVE_CLIENT_ID, GDRIVE_CLIENT_SECRET, GDRIVE_REFRESH_TOKEN.

Exit codes
  0 done (or queue empty)   2 refused (missing secrets, bad queue, bad config)
  3 run folder not found    4 hash mismatch, folder-level problem, or unexpected Drive/IO failure
  (4 takes precedence over 3)
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import os
import re
import shutil
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from ps_generate import Log, Redactor, load_config  # noqa: E402  (reused redaction, T-0012)

REPO_ROOT = TOOLS.parent
DEFAULT_QUEUE = "tools/state/codex-review-queue.txt"
DEFAULT_OUT = "_review"
STATUS_FILE = "FETCH_STATUS.txt"
PROVENANCE_GLOB = "projects/PS-MAIN/runs/*provenance*.csv"

# FND-3: pinned endpoints; the config must agree or the run is refused.
PINNED_TOKEN_URL = "https://oauth2.googleapis.com/token"
PINNED_API_BASE = "https://www.googleapis.com/drive/v3"

EXIT_OK, EXIT_REFUSED, EXIT_MISSING, EXIT_FAILED = 0, 2, 3, 4

FOLDER_MIME = "application/vnd.google-apps.folder"
IMAGE_MIMES = {"image/jpeg", "image/png"}
IMAGE_EXTS = {".jpg", ".jpeg", ".png"}
SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._\-]*$")
VIEW_LONG_SIDE = 1600
JPEG_QUALITY = 90
ERR_MAX = 300


class Refused(Exception):
    """Precondition failed before any Drive call (exit 2)."""


class FolderMissing(Exception):
    """A queued run folder does not exist under 01-generated (exit 3)."""


class FolderError(Exception):
    """A folder-level problem: this run folder is skipped, others continue (exit 4)."""


class FetchFailed(Exception):
    """Unexpected Drive or file-system failure: the run stops (exit 4)."""


class ReadOnlyViolation(Exception):
    """An HTTP call other than a Drive GET or the token refresh was attempted."""


def utcnow() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------------------------------------------------------------- queue / provenance
def parse_queue(text: str) -> list[str]:
    """One run-folder name per line; blank lines and '#' comments (whole-line or trailing) ignored;
    duplicates removed (first kept). Names must be plain folder names (no paths, no quotes)."""
    names: list[str] = []
    bad: list[str] = []
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        if not SAFE_NAME.match(line) or ".." in line:
            bad.append(f"line {n}: {line!r}")
            continue
        if line not in names:
            names.append(line)
    if bad:
        raise Refused("invalid run-folder name(s) in queue: " + "; ".join(bad))
    return names


def load_provenance(repo_root: Path, glob: str = PROVENANCE_GLOB) -> dict[tuple[str, str], dict]:
    """(run_id, file_name) -> provenance row, from every provenance CSV."""
    rows: dict[tuple[str, str], dict] = {}
    for p in sorted(repo_root.glob(glob)):
        with p.open(newline="", encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                run, name = (r.get("run_id") or "").strip(), (r.get("file_name") or "").strip()
                if run and name:
                    rows[(run, name)] = r
    return rows


def check_endpoints(cfg: dict) -> None:
    d = cfg.get("drive") or {}
    bad = []
    if (d.get("token_url") or PINNED_TOKEN_URL) != PINNED_TOKEN_URL:
        bad.append(f"drive.token_url must be {PINNED_TOKEN_URL}")
    if (d.get("api_base") or PINNED_API_BASE).rstrip("/") != PINNED_API_BASE:
        bad.append(f"drive.api_base must be {PINNED_API_BASE}")
    if bad:
        raise Refused("config endpoints differ from the pinned values: " + "; ".join(bad))


def _digest(path: Path, algo: str) -> str:
    h = hashlib.new(algo)
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- read-only Drive client
class ReadOnlyDrive:
    def __init__(self, session, cfg: dict, client_id: str, client_secret: str, refresh_token: str,
                 redact: Redactor, sleep: Callable = time.sleep) -> None:
        d = cfg["drive"]
        self.s, self.redact, self.sleep = session, redact, sleep
        self.api = PINNED_API_BASE
        self.token_url = PINNED_TOKEN_URL
        self.timeout = d.get("timeout_s", 300)
        self.max_retries = d.get("max_retries", 2)
        self._cid, self._csec, self._rt = client_id, client_secret, refresh_token
        self._token = ""
        self.refreshes = 0

    # every request passes through here: the read-only rule is enforced before sending
    def _guard(self, method: str, url: str) -> None:
        if method == "post" and url == self.token_url:
            return
        if method == "get" and (url == self.api + "/files" or url.startswith(self.api + "/files/")):
            return
        raise ReadOnlyViolation(f"refused {method.upper()} {url}: this tool is read-only on Drive")

    def _err(self, full: str) -> str:
        return self.redact(full)[:ERR_MAX]  # FND-1: redact the whole text first, then truncate

    def _call(self, method: str, url: str, what: str, auth: bool = True, **kw):
        self._guard(method, url)
        attempt, refreshed, last = 0, False, ""
        while True:
            headers = {}
            if auth:
                if not self._token:
                    self.refresh()
                headers["Authorization"] = f"Bearer {self._token}"
            try:
                resp = getattr(self.s, method)(url, headers=headers, timeout=self.timeout, **kw)
            except Exception as e:
                last = self._err(f"{type(e).__name__}: {e}")
            else:
                if resp.status_code < 300:
                    return resp
                if resp.status_code == 401 and auth and not refreshed:
                    refreshed = True
                    self.refresh()
                    continue
                last = self._err(f"HTTP {resp.status_code}: {getattr(resp, 'text', '')}")
                if resp.status_code not in (429, 500, 502, 503, 504):
                    raise FetchFailed(f"Drive {what} failed: {last}")
            if attempt >= self.max_retries:
                raise FetchFailed(f"Drive {what} failed: {last}")
            attempt += 1
            self.sleep(2 ** attempt)

    def _json(self, resp, what: str) -> dict:
        try:
            data = resp.json()
        except Exception:
            data = None
        if not isinstance(data, dict):
            raise FetchFailed(f"Drive {what}: response is not a JSON object")
        return data

    def refresh(self) -> None:
        resp = self._call("post", self.token_url, "token refresh", auth=False, data={
            "client_id": self._cid, "client_secret": self._csec,
            "refresh_token": self._rt, "grant_type": "refresh_token"})
        tok = self._json(resp, "token refresh").get("access_token", "")
        if not tok:
            raise FetchFailed("Drive token refresh returned no access token")
        self.redact.add(tok)
        self._token = tok
        self.refreshes += 1

    def list_children(self, parent: str, extra_q: str = "") -> list[dict]:
        q = f"'{parent}' in parents and trashed = false" + (f" and {extra_q}" if extra_q else "")
        out, page = [], None
        while True:
            params = {"q": q, "fields": "nextPageToken,files(id,name,mimeType,size,md5Checksum)",
                      "pageSize": "1000", "supportsAllDrives": "true", "includeItemsFromAllDrives": "true"}
            if page:
                params["pageToken"] = page
            data = self._json(self._call("get", self.api + "/files", "files.list", params=params), "files.list")
            out.extend(data.get("files") or [])
            page = data.get("nextPageToken")
            if not page:
                return out

    def find_run_folder(self, parent: str, name: str) -> str:
        hits = self.list_children(parent, f"name = '{name}' and mimeType = '{FOLDER_MIME}'")
        hits = [h for h in hits if h.get("name") == name and h.get("mimeType") == FOLDER_MIME]
        if not hits:
            raise FolderMissing(f"run folder '{name}' not found under 01-generated ({parent})")
        if len(hits) > 1:
            raise FolderError(f"{len(hits)} folders named '{name}' under 01-generated; "
                              "folder skipped - resolve the duplicate on Drive first")
        return hits[0]["id"]

    def download(self, file_id: str) -> bytes:
        resp = self._call("get", f"{self.api}/files/{file_id}", "files.get media",
                          params={"alt": "media", "supportsAllDrives": "true"})
        return resp.content


# ---------------------------------------------------------------- crops
def _fit(im, long_side: int):
    w, h = im.size
    scale = long_side / max(w, h)
    if scale >= 1:
        return im.copy()
    from PIL import Image
    return im.resize((max(1, round(w * scale)), max(1, round(h * scale))), Image.LANCZOS)


def _to_rgb(im):
    """EXIF orientation applied; transparency composited onto white (FND-9)."""
    from PIL import Image, ImageOps
    im = ImageOps.exif_transpose(im)
    if im.mode == "P" and "transparency" in im.info:
        im = im.convert("RGBA")
    if im.mode in ("RGBA", "LA", "PA"):
        rgba = im.convert("RGBA")
        bg = Image.new("RGB", rgba.size, (255, 255, 255))
        bg.paste(rgba, mask=rgba.getchannel("A"))
        return bg
    return im.convert("RGB")


def crop_targets(crops_dir: Path, stem: str) -> list[Path]:
    return [crops_dir / f"{stem}__view.jpg"] + [crops_dir / f"{stem}__q{i}.jpg" for i in range(1, 5)]


def make_crops(src: Path, crops_dir: Path, force: bool = False) -> list[Path]:
    """Write <stem>__view.jpg and <stem>__q1..q4.jpg; existing ones are kept unless force (idempotent)."""
    from PIL import Image
    targets = crop_targets(crops_dir, src.stem)
    if not force and all(t.is_file() and t.stat().st_size > 0 for t in targets):
        return []
    crops_dir.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im0:
        im = _to_rgb(im0)
    w, h = im.size
    mx, my = w // 2, h // 2
    boxes = [(0, 0, mx, my), (mx, 0, w, my), (0, my, mx, h), (mx, my, w, h)]
    pieces = [_fit(im, VIEW_LONG_SIDE)] + [_fit(im.crop(b), VIEW_LONG_SIDE) for b in boxes]
    written = []
    for t, piece in zip(targets, pieces):
        tmp = t.with_suffix(".part")
        piece.save(tmp, "JPEG", quality=JPEG_QUALITY)
        tmp.replace(t)
        written.append(t)
    return written


# ---------------------------------------------------------------- run
@dataclass
class Summary:
    started: str = field(default_factory=utcnow)
    queued: list[str] = field(default_factory=list)
    folders: list[str] = field(default_factory=list)
    files: int = 0
    verified: list[str] = field(default_factory=list)        # downloaded and hash-checked now
    skipped: list[str] = field(default_factory=list)         # already present, hash ok
    bytes: int = 0
    crops: int = 0
    mismatches: list[str] = field(default_factory=list)
    rejected: list[str] = field(default_factory=list)        # earlier local copies moved to _rejected/
    no_provenance: list[str] = field(default_factory=list)
    provenance_not_on_drive: list[str] = field(default_factory=list)
    missing_folders: list[str] = field(default_factory=list)
    folder_errors: list[str] = field(default_factory=list)


def _is_image(meta: dict) -> bool:
    if meta.get("mimeType") == FOLDER_MIME:
        return False
    return meta.get("mimeType") in IMAGE_MIMES or Path(meta.get("name", "")).suffix.lower() in IMAGE_EXTS


def _local_ok(path: Path, expected_sha: str, meta: dict) -> bool:
    if not path.is_file():
        return False
    if expected_sha:
        return _digest(path, "sha256") == expected_sha
    if meta.get("md5Checksum"):
        return _digest(path, "md5") == meta["md5Checksum"].lower()
    return bool(meta.get("size")) and str(path.stat().st_size) == str(meta["size"])


def reject_local(dest: Path, name: str) -> list[str]:
    """FND-2: move an existing original and its crops to <dest>/_rejected/ (crops to _rejected/crops/)."""
    moved = []
    rej = dest / "_rejected"
    src = dest / name
    if src.is_file():
        rej.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(rej / name))
        moved.append(name)
    for t in crop_targets(dest / "crops", Path(name).stem):
        if t.is_file():
            (rej / "crops").mkdir(parents=True, exist_ok=True)
            shutil.move(str(t), str(rej / "crops" / t.name))
            moved.append(f"crops/{t.name}")
    return moved


def validate_listing(run: str, images: list[dict]) -> None:
    names, stems = set(), {}
    for meta in images:
        name = meta.get("name", "")
        if not SAFE_NAME.match(name) or ".." in name:
            raise FolderError(f"[{run}] unsafe file name on Drive: {name!r}; folder skipped")
        if name in names:
            raise FolderError(f"[{run}] duplicate file name on Drive: {name}; folder skipped")
        names.add(name)
        stem = Path(name).stem
        if stem in stems:
            raise FolderError(f"[{run}] two images share the stem '{stem}' ({stems[stem]}, {name}); "
                              "their crops would collide; folder skipped")
        stems[stem] = name


def fetch_folder(drive: ReadOnlyDrive, parent: str, run: str, out_root: Path,
                 prov: dict[tuple[str, str], dict], log: Log, summ: Summary) -> None:
    fid = drive.find_run_folder(parent, run)
    images = sorted((m for m in drive.list_children(fid) if _is_image(m)), key=lambda m: m.get("name", ""))
    validate_listing(run, images)
    dest = out_root / run
    crops = dest / "crops"
    dest.mkdir(parents=True, exist_ok=True)
    summ.folders.append(run)
    log(f"[{run}] {len(images)} image(s) on Drive")
    seen = set()
    for meta in images:
        name = meta["name"]
        seen.add(name)
        summ.files += 1
        key = f"{run}/{name}"
        row = prov.get((run, name))
        expected = (row.get("sha256") or "").strip().lower() if row else ""
        if not row:
            summ.no_provenance.append(key)
        path = dest / name
        fresh = False
        if _local_ok(path, expected, meta):
            summ.skipped.append(key)
            log(f"[{run}] skip {name} (already present, hash ok)")
        else:
            data = drive.download(meta["id"])
            got = hashlib.sha256(data).hexdigest()
            md5 = (meta.get("md5Checksum") or "").lower()
            reason = ""
            if expected and got != expected:
                reason = f"provenance sha256 {expected[:16]}... vs downloaded {got[:16]}..."
            elif not expected and md5 and hashlib.md5(data).hexdigest() != md5:  # noqa: S324
                reason = "Drive md5Checksum does not match the download"
            if reason:
                summ.mismatches.append(f"{key}: {reason}")
                moved = reject_local(dest, name)
                summ.rejected.extend(f"{run}/_rejected/{m}" for m in moved)
                log(f"[{run}] HASH MISMATCH {name}: not saved" +
                    (f"; earlier local copy moved to _rejected/ ({len(moved)} file(s))" if moved else ""))
                continue
            tmp = path.with_name(path.name + ".part")
            tmp.write_bytes(data)
            tmp.replace(path)
            summ.verified.append(key + ("" if expected else " (md5/no provenance row)"))
            summ.bytes += len(data)
            fresh = True
            log(f"[{run}] got {name} ({len(data)} bytes, {'sha256 verified' if expected else 'no provenance row'})")
        try:
            summ.crops += len(make_crops(path, crops, force=fresh))
        except Exception as e:
            raise FetchFailed(f"[{run}] cannot make review crops for {name}: {type(e).__name__}: {e}") from e
    for (r, n), row in prov.items():
        if r == run and n not in seen and (row.get("drive_file_id") or "").strip():
            summ.provenance_not_on_drive.append(f"{run}/{n}")


def read_secrets(cfg: dict, env: dict, redact: Redactor) -> tuple[dict, list[str]]:
    d = cfg["drive"]
    vals, problems = {}, []
    for n in (d["client_id_env"], d["client_secret_env"], d["refresh_token_env"]):
        raw = env.get(n) or ""
        redact.add(raw)
        v = raw.strip()
        if not v:
            problems.append(f"{n} not set")
        elif re.search(r"\s", v):
            problems.append(f"{n} contains whitespace inside the value")
        vals[n] = v
    return vals, problems


def summary_lines(summ: Summary) -> list[str]:
    lines = [f"folders: {len(summ.folders)}   files: {summ.files}   downloaded: {len(summ.verified)}   "
             f"skipped: {len(summ.skipped)}   bytes: {summ.bytes}   crops written: {summ.crops}   "
             f"mismatches: {len(summ.mismatches)}"]
    for title, items in (("mismatch", summ.mismatches), ("rejected (moved)", summ.rejected),
                         ("folder error", summ.folder_errors)):
        lines += [f"  {title}: {m}" for m in items]
    if summ.missing_folders:
        lines.append("missing folders: " + ", ".join(summ.missing_folders))
    if summ.no_provenance:
        lines.append(f"files without a provenance row (hash not verified against provenance): {len(summ.no_provenance)}")
        lines += [f"  {n}" for n in summ.no_provenance]
    if summ.provenance_not_on_drive:
        lines.append(f"provenance rows with a drive_file_id but no file in the Drive folder: "
                     f"{len(summ.provenance_not_on_drive)}")
        lines += [f"  {n}" for n in summ.provenance_not_on_drive]
    return lines


def print_summary(summ: Summary, log: Log) -> None:
    log("=== SUMMARY fetch_drive_review ===")
    for line in summary_lines(summ):
        log(line)
    log("=== END SUMMARY ===")


def write_status(out_root: Path | None, summ: Summary, code: int, outcome: str, message: str,
                 redact: Redactor, log: Log) -> None:
    """FND-4(b): redacted status file for the auditor, written on every run."""
    if out_root is None:
        return
    def section(title: str, items: list[str]) -> list[str]:
        return [f"{title}: {len(items)}"] + [f"  {i}" for i in items]
    body = [
        "# FETCH_STATUS - written by tools/fetch_drive_review.py (PS-MAIN-T-0017); do not commit",
        f"started_utc: {summ.started}",
        f"finished_utc: {utcnow()}",
        f"outcome: {outcome}   exit_code: {code}",
        f"message: {message or '-'}",
        f"queued_folders: {', '.join(summ.queued) or '-'}",
        *section("folders_fetched", summ.folders),
        *section("missing_folders", summ.missing_folders),
        *section("folder_errors (folder skipped)", summ.folder_errors),
        *section("files_verified (downloaded this run)", summ.verified),
        *section("files_skipped (already present, hash ok)", summ.skipped),
        *section("files_rejected (hash mismatch, not saved)", summ.mismatches),
        *section("earlier_copies_moved_to__rejected", summ.rejected),
        *section("files_without_provenance_row", summ.no_provenance),
        *section("files_missing (provenance row with drive_file_id, not on Drive)", summ.provenance_not_on_drive),
        f"bytes_downloaded: {summ.bytes}   crops_written: {summ.crops}",
    ]
    try:
        out_root.mkdir(parents=True, exist_ok=True)
        tmp = out_root / (STATUS_FILE + ".part")
        tmp.write_text(redact("\n".join(body) + "\n"), encoding="utf-8")
        tmp.replace(out_root / STATUS_FILE)
    except OSError as e:
        log(f"WARNING: cannot write {STATUS_FILE}: {type(e).__name__}: {e}")


def main(argv: list[str] | None = None, *, session=None, env: dict | None = None,
         repo_root: Path | None = None, config: dict | None = None, sleep: Callable = time.sleep) -> int:
    ap = argparse.ArgumentParser(description="Download queued Drive run folders into _review/ (read-only)")
    ap.add_argument("--queue", default=DEFAULT_QUEUE, help=f"queue file (default {DEFAULT_QUEUE})")
    ap.add_argument("--out", default=DEFAULT_OUT, help=f"output folder (default {DEFAULT_OUT})")
    ap.add_argument("--config", help="config JSON (default tools/config/ps-generate.json)")
    args = ap.parse_args(argv)

    env = dict(os.environ) if env is None else env
    repo_root = (repo_root or REPO_ROOT).resolve()
    redact = Redactor()
    log = Log(redact)
    summ = Summary()
    out_root = Path(args.out) if Path(args.out).is_absolute() else repo_root / args.out
    code, outcome, message = EXIT_OK, "OK", ""
    try:
        cfg = config or load_config(Path(args.config) if args.config else None)
        secrets, problems = read_secrets(cfg, env, redact)
        check_endpoints(cfg)
        qpath = Path(args.queue) if Path(args.queue).is_absolute() else repo_root / args.queue
        if not qpath.is_file():
            raise Refused(f"queue file not found: {args.queue}")
        runs = parse_queue(qpath.read_text(encoding="utf-8"))
        summ.queued = runs
        if not runs:
            message = f"queue {args.queue} is empty: nothing to fetch"
            log(message)
        else:
            if problems:
                raise Refused("; ".join(problems))
            parent = (cfg["drive"].get("generated_folder_id") or "").strip()
            if not parent:
                raise Refused("drive.generated_folder_id is not set in the config")
            prov = load_provenance(repo_root)
            if session is None:
                import requests
                session = requests.Session()
            d = cfg["drive"]
            drive = ReadOnlyDrive(session, cfg, secrets[d["client_id_env"]], secrets[d["client_secret_env"]],
                                  secrets[d["refresh_token_env"]], redact, sleep=sleep)
            log(f"queue: {len(runs)} run folder(s); output: {out_root}")
            for run in runs:
                try:
                    fetch_folder(drive, parent, run, out_root, prov, log, summ)
                except FolderMissing as e:
                    summ.missing_folders.append(run)
                    log(f"ERROR: {e}")
                except FolderError as e:
                    summ.folder_errors.append(str(e))
                    log(f"ERROR: {e}")
            if summ.mismatches or summ.folder_errors:
                code, outcome = EXIT_FAILED, "FAILED"
                message = (f"{len(summ.mismatches)} hash mismatch(es) (files not saved); "
                           f"{len(summ.folder_errors)} folder error(s)")
            elif summ.missing_folders:
                code, outcome = EXIT_MISSING, "FAILED"
                message = f"run folder(s) not found on Drive: {', '.join(summ.missing_folders)}"
    except Refused as e:
        code, outcome, message = EXIT_REFUSED, "REFUSED", str(e)
    except (FetchFailed, ReadOnlyViolation) as e:
        code, outcome, message = EXIT_FAILED, "FAILED", str(e)
    except Exception as e:  # never leak a traceback that might include headers
        code, outcome, message = EXIT_FAILED, "FAILED", f"internal error {type(e).__name__}: {e}"
    message = redact(message)
    if outcome != "REFUSED":
        print_summary(summ, log)
    write_status(out_root, summ, code, outcome, message, redact, log)
    log(f"{outcome}: {message}" if message and outcome != "OK" else "OK" + (f" ({message})" if message else ""))
    return code


if __name__ == "__main__":
    sys.exit(main())
