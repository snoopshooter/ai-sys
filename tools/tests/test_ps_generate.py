"""Tests for tools/ps_generate.py and tools/gdrive_oauth_setup.py (PS-MAIN-T-0012 r2).
All Gemini and Drive HTTP is mocked; sockets are blocked by conftest.py (FND-16)."""
from __future__ import annotations

import base64
import csv
import datetime as dt
import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from PIL import Image

import gdrive_oauth_setup as oauth
import ps_generate as pg

REPO = Path(__file__).resolve().parents[2]
SECRETS = {
    "GEMINI_API_KEY": "gk-test-SECRET-gemini-0123456789",
    "GDRIVE_CLIENT_ID": "cid-test-123.apps.example",
    "GDRIVE_CLIENT_SECRET": "csec-test-SECRET-abcdef",
    "GDRIVE_REFRESH_TOKEN": "rt-test-SECRET-refresh-xyz",
}
ACCESS_TOKEN = "at-test-SECRET-access-777"
BATCH_REL = "projects/PS-MAIN/outputs/PS-MAIN-A-0005__prompt-batch__r2.csv"
HEADER = ["shot ID", "variant", "prompt", "negative prompt", "parameters", "aspect ratio", "image count", "pilot flag"]


def stamp(hours_ago: float = 1.0) -> str:
    return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=hours_ago)).strftime("%Y-%m-%dT%H:%MZ")


# ---------------------------------------------------------------- fakes
def png(w: int, h: int) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (w, h), (120, 30, 200)).save(buf, "PNG")
    return buf.getvalue()


class Resp:
    def __init__(self, status=200, payload=None, text=None, headers=None):
        self.status_code = status
        self._payload = payload
        self.text = text if text is not None else json.dumps(payload) if payload is not None else ""
        self.headers = headers or {}

    def json(self):
        if self._payload is None:
            raise ValueError("no json")
        return self._payload


USAGE = {"promptTokenCount": 40, "candidatesTokenCount": 1290, "thoughtsTokenCount": 200, "totalTokenCount": 1530}


def image_resp(w=64, h=36, mime="image/png", version="gemini-3.1-flash-image-001", usage=USAGE):
    return Resp(200, {"candidates": [{"content": {"parts": [
        {"text": "here"}, {"inlineData": {"mimeType": mime, "data": base64.b64encode(png(w, h)).decode()}}]},
        "finishReason": "STOP"}], "modelVersion": version, "usageMetadata": usage})


def blocked_resp():
    return Resp(200, {"candidates": [{"finishReason": "IMAGE_SAFETY"}], "modelVersion": "v"})


def noimage_resp():
    return Resp(200, {"candidates": [{"content": {"parts": [{"text": "sorry"}]}, "finishReason": "STOP"}]})


class FakeSession:
    """Routes Gemini and Drive calls; records every call."""

    def __init__(self, gemini=None, upload_fail=False, gen_folders=1, expires_in=3599, put_script=None,
                 drive_get=None):
        self.gemini = list(gemini or [])
        self.calls = []
        self.gemini_bodies = []
        self.upload_fail = upload_fail
        self.gen_folders = gen_folders
        self.expires_in = expires_in
        self.put_script = list(put_script or [])  # Resp objects returned by successive PUTs before normal ones
        self.drive_get = drive_get
        self.n_files = 0
        self.refreshes = 0
        self.created = []
        self.tokens_seen = []

    def _rec(self, method, url, kw):
        self.calls.append((method, url, kw))
        auth = (kw.get("headers") or {}).get("Authorization")
        if auth:
            self.tokens_seen.append(auth)

    def post(self, url, **kw):
        self._rec("post", url, kw)
        if "generativelanguage" in url:
            self.gemini_bodies.append(kw["json"])
            nxt = self.gemini.pop(0) if self.gemini else image_resp()
            if isinstance(nxt, BaseException):
                raise nxt
            return nxt
        if url.endswith("/token"):
            self.refreshes += 1
            return Resp(200, {"access_token": f"{ACCESS_TOKEN}-{self.refreshes}", "expires_in": self.expires_in})
        if "/upload/drive/v3/files" in url:
            return Resp(200, {}, headers={"Location": f"https://upload.example/session/{len(self.calls)}"})
        if url.endswith("/drive/v3/files"):
            self.created.append(kw["json"])
            return Resp(200, {"id": "folder-" + kw["json"]["name"]})
        raise AssertionError(f"unexpected POST {url}")

    def get(self, url, **kw):
        self._rec("get", url, kw)
        if self.drive_get is not None:
            return self.drive_get(url, kw)
        if url.endswith("/drive/v3/files"):
            return Resp(200, {"files": [{"id": f"gen-{i}", "name": "01-generated"} for i in range(self.gen_folders)]})
        raise AssertionError(f"unexpected GET {url}")

    def put(self, url, **kw):
        self._rec("put", url, kw)
        if self.put_script:
            return self.put_script.pop(0)
        if self.upload_fail:
            return Resp(503, text="backend error")
        self.n_files += 1
        return Resp(200, {"id": f"drive-file-{self.n_files}"})

    def n_gemini(self):
        return sum(1 for m, u, _ in self.calls if "generativelanguage" in u)


# ---------------------------------------------------------------- fixtures
def write_batch(root: Path, rows, rel=BATCH_REL):
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(HEADER)
        w.writerows(rows)
    return p


def write_manifest(root: Path, mid="PS-MAIN-M-0001", risk="R1", gate="ORCH", approvals=None,
                   extra="cost cap USD 5.00; min MP 0.001; model gemini-3.1-flash-image; imageSize 4K",
                   batch=BATCH_REL, tamper=False, checksum=True):
    approvals = approvals if approvals is not None else f"APPROVED ORCH-PS-MAIN {stamp(1)}"
    text = f"""=== MANIFEST {mid} ===
project / target / environment: PS-MAIN / Gemini + Drive / production   risk: {risk}   gate: {gate}
objective: test run
source artifacts: {batch}
backup / export: none
expected before: folder exists
actions:
 1. tools/ps_generate.py Gemini generateContent payload {batch}   reversible: yes (delete files)
canary: first 3 · verify: size · then rest
expected after / verification: one row per file
rollback plan: delete run folder
extra stop conditions (beyond P-OPS§4): {extra}
checksum: sha256:0
approvals: {approvals}
=== END MANIFEST ===
"""
    if checksum:
        text = text.replace("checksum: sha256:0", "checksum: " + pg.manifest_checksum(text))
    if tamper:
        text = text.replace("objective: test run", "objective: test run, edited after checksum")
    p = root / "projects/PS-MAIN/manifests" / f"{mid}.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p.relative_to(root).as_posix()


@pytest.fixture
def repo(tmp_path):
    (tmp_path / "tools/state").mkdir(parents=True)
    (tmp_path / "tools/state/ps-main-asset-counter.txt").write_text("1000\n")  # DR-0058(b): images from A-1001
    (tmp_path / "registers").mkdir()
    (tmp_path / "registers/REGISTRY.md").write_text("| PS-MAIN-A-0011 | shot lists |\n")
    (tmp_path / "projects/PS-MAIN/runs").mkdir(parents=True)
    return tmp_path


ROWS_2x2 = [
    ["S01", "a", "A lemon on a blue plate, studio light", "text, logos, watermark", "seed=42", "16:9", "2", "yes"],
    ["S02", "b", "Vertical farm interior under LED light.", "people", "", "3:2", "2", "no"],
]
ONE = [["S01", "a", "p", "", "", "1:1", "1", "no"]]


def fixture_config(generated_folder_id=""):
    """DR-0075: tests never depend on the shipped `generated_folder_id`; they set it explicitly.
    Default "" exercises the r2 lookup path (single app-created folder / create in root)."""
    cfg = pg.load_config()
    cfg["drive"]["generated_folder_id"] = generated_folder_id
    return cfg


def run(repo, manifest, session, capsys=None, extra_args=(), env=None, **kw):
    kw.setdefault("config", fixture_config())
    code = pg.main([*extra_args, manifest], session=session, env=dict(env or SECRETS), repo_root=repo,
                   sleep=lambda s: None, **kw)
    out = capsys.readouterr().out if capsys else ""
    return code, out


def prov_rows(repo, mid="PS-MAIN-M-0001"):
    files = sorted((repo / "projects/PS-MAIN/runs").glob(f"{mid}__run-*-provenance__r1.csv"))
    assert files
    with files[-1].open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh)), files[-1]


def runlog(repo, mid="PS-MAIN-M-0001"):
    files = sorted((repo / "projects/PS-MAIN/runs").glob(f"{mid}__run-*-runlog__r1.md"))
    assert files
    return files[-1].read_text(encoding="utf-8")


def counter(repo):
    return int((repo / "tools/state/ps-main-asset-counter.txt").read_text())


def assert_no_secrets(*texts):
    for t in texts:
        for s in list(SECRETS.values()) + [ACCESS_TOKEN]:
            assert s not in t


# ---------------------------------------------------------------- happy path (AC1, AC2, AC4)
def test_happy_path_two_rows_two_images(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession()
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_OK, out
    rows, prov = prov_rows(repo)
    assert len(rows) == 4 and s.n_gemini() == 4 and s.n_files == 4
    for col in ["asset_id", "file_name", "shot_id", "variant", "prompt_sent", "negative_prompt_sent", "model",
                "model_version", "aspect_ratio", "image_size_requested", "width", "height", "mp", "mime", "seed",
                "datetime_utc", "run_id", "manifest_id", "cost_estimate_usd", "drive_file_id", "post_processing",
                "prompt_tokens", "candidates_tokens", "thoughts_tokens"]:
        assert col in rows[0]
    assert [r["asset_id"] for r in rows] == ["PS-MAIN-A-1001", "PS-MAIN-A-1002", "PS-MAIN-A-1003", "PS-MAIN-A-1004"]
    assert [r["file_name"] for r in rows] == ["PS-MAIN-A-1001_s01-va-i1.png", "PS-MAIN-A-1002_s01-va-i2.png",
                                              "PS-MAIN-A-1003_s02-vb-i1.png", "PS-MAIN-A-1004_s02-vb-i2.png"]
    r0 = rows[0]
    assert r0["manifest_id"] == "PS-MAIN-M-0001" and r0["run_id"].startswith("PS-MAIN-M-0001-run1-")
    assert r0["model"] == "gemini-3.1-flash-image" and r0["model_version"] == "gemini-3.1-flash-image-001"
    assert (r0["width"], r0["height"], r0["mime"]) == ("64", "36", "image/png")
    assert r0["seed"] == "42" and rows[2]["seed"] == "n/a"
    assert r0["post_processing"] == "none" and r0["drive_file_id"] == "drive-file-1"
    assert r0["cost_estimate_usd"] == "0.151" and r0["image_size_requested"] == "4K"
    assert (r0["prompt_tokens"], r0["candidates_tokens"], r0["thoughts_tokens"]) == ("40", "1290", "200")
    assert counter(repo) == 1004
    rl = runlog(repo)
    assert rl.startswith("=== RUNLOG PS-MAIN-M-0001 run 1 ===") and rl.rstrip().endswith("=== END RUNLOG ===")
    assert "outcome: COMPLETE · exit code 0" in rl and "\ngenerated: 4\n" in rl
    assert "| 4 | 4 | 0 | 4 | 0 | 0 | 0 | 0.604 | 5.00 |" in rl
    assert "prompt 160 · candidates 5160 · thoughts 800 · total 6120" in rl
    assert "folder ID: gen-0 (found (app-created))" in rl
    puts = [kw["data"] for m_, u, kw in s.calls if m_ == "put"]
    assert [hashlib.sha256(b).hexdigest() for b in puts] == [r["sha256"] for r in rows]  # no re-encode
    run_folder = [j for j in s.created if j["name"] == r0["run_id"]][0]
    assert run_folder["parents"] == ["gen-0"]
    assert_no_secrets(out, prov.read_text(), rl)


# ---------------------------------------------------------------- refusals (AC2, FND-3, FND-8)
@pytest.mark.parametrize("approvals", ["…", "pending ORCH review", f"NOT APPROVED ORCH-PS-MAIN {stamp()}",
                                       f"UNAPPROVED ORCH-PS-MAIN {stamp()}", "DRAFT"])
def test_refuses_unapproved(repo, capsys, approvals):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, approvals=approvals)
    s = FakeSession()
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_REFUSED and "[FAIL] approvals" in out
    assert s.calls == [] and counter(repo) == 1000


@pytest.mark.parametrize("approvals,needle", [
    ("APPROVED ORCH-PS-MAIN", "timestamp missing"),
    ("APPROVED ORCH-PS-MAIN 2026-11-15", "not in UTC"),
    ("APPROVED ORCH-PS-MAIN 2026-11-15T10:00+05:00", "not in UTC"),
    (f"APPROVED ORCH-PS-MAIN {stamp(73)}", "expired"),
    (f"APPROVED ORCH-PS-MAIN {stamp(-0.5)}", "in the future"),
])
def test_real_run_refuses_bad_approval_timestamp(repo, capsys, approvals, needle):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, approvals=approvals)
    s = FakeSession()
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_REFUSED and "[FAIL] approval timestamp" in out and needle in out and s.calls == []
    # plain dry run only warns; strict dry run (CI preflight) refuses
    code, out = run(repo, m, FakeSession(), capsys, extra_args=("--dry-run",))
    assert code == pg.EXIT_OK and "a real run will refuse" in out
    code, out = run(repo, m, FakeSession(), capsys, extra_args=("--dry-run", "--strict"))
    assert code == pg.EXIT_REFUSED


def test_small_clock_skew_accepted(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, approvals=f"APPROVED ORCH-PS-MAIN {stamp(-0.1)}")  # 6 min ahead < 10 min
    assert run(repo, m, FakeSession(), capsys)[0] == pg.EXIT_OK


def test_approval_time_parser():
    assert pg.approval_time("approvals: APPROVED ORCH-PS-MAIN 2026-11-15T21:00Z")[0] == \
        dt.datetime(2026, 11, 15, 21, 0, tzinfo=dt.timezone.utc)
    assert pg.approval_time("approvals: APPROVED x 2026-11-15T21:00:30Z")[0].second == 30
    for bad in ["2026-11-15T10:00+05:00", "2026-11-15 10:00", "2026-11-15", "2026-13-40T10:00Z", ""]:
        assert pg.approval_time(f"approvals: APPROVED {bad}")[0] is None


@pytest.mark.parametrize("gate,approvals,ok", [
    ("ORCH", "APPROVED ORCH-PS-MAIN {t}", True),
    ("ORCH", "APPROVED Principal {t}", False),
    ("PRINCIPAL", "APPROVED Principal {t}", True),
    ("PRINCIPAL", "APPROVED ORCH-PS-MAIN {t}", False),
    ("OPS", "APPROVED ORCH-PS-MAIN {t}", False),
    ("ORCH", "APPROVED ORCH-PS-MAINX {t}", False),
])
def test_gate_and_approver_must_match(repo, capsys, gate, approvals, ok):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, gate=gate, approvals=approvals.format(t=stamp()))
    code, out = run(repo, m, FakeSession(), capsys, extra_args=("--dry-run", "--strict"))
    assert (code == pg.EXIT_OK) is ok
    assert ("[PASS] gate and approver match" in out) is ok


def test_refuses_bad_checksum(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, tamper=True)
    s = FakeSession()
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_REFUSED and "[FAIL] checksum matches" in out and s.calls == []


def test_refuses_missing_checksum(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, checksum=False)
    code, out = run(repo, m, FakeSession(), capsys)
    assert code == pg.EXIT_REFUSED and "[FAIL] checksum matches" in out


def test_refuses_r2(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, risk="R2")
    s = FakeSession()
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_REFUSED and "[FAIL] risk R1" in out and s.calls == []


def test_refuses_batch_without_revision(repo, capsys):
    rel = "projects/PS-MAIN/outputs/prompt-batch.csv"
    write_batch(repo, ROWS_2x2, rel=rel)
    m = write_manifest(repo, batch=rel)
    code, out = run(repo, m, FakeSession(), capsys)
    assert code == pg.EXIT_REFUSED and "no revision" in out


def test_refuses_manifest_outside_manifests_dir(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    dst = repo / "tools/samples/PS-MAIN-M-0001.md"
    dst.parent.mkdir(parents=True)
    shutil.move(str(repo / m), dst)
    s = FakeSession()
    code, out = run(repo, "tools/samples/PS-MAIN-M-0001.md", s, capsys)
    assert code == pg.EXIT_REFUSED and "[FAIL] manifest filed in" in out and s.calls == []


def test_refuses_missing_cost_cap(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, extra="min MP 0.001")
    code, out = run(repo, m, FakeSession(), capsys)
    assert code == pg.EXIT_REFUSED and "[FAIL] cost cap USD set" in out


def test_refuses_unsupported_parameter(repo, capsys):
    write_batch(repo, [ROWS_2x2[0][:4] + ["guidance=7"] + ROWS_2x2[0][5:]])
    m = write_manifest(repo)
    code, out = run(repo, m, FakeSession(), capsys)
    assert code == pg.EXIT_REFUSED and "unsupported parameter 'guidance'" in out


def test_refuses_missing_env_secret(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    env = dict(SECRETS)
    del env["GDRIVE_REFRESH_TOKEN"]
    s = FakeSession()
    code, out = run(repo, m, s, capsys, env=env)
    assert code == pg.EXIT_REFUSED and "GDRIVE_REFRESH_TOKEN not set" in out and s.calls == []
    assert_no_secrets(out)


# ---------------------------------------------------------------- prior runs (FND-6)
def test_second_run_of_same_manifest_refused_unless_continuation(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    assert run(repo, m, FakeSession(), capsys, now=dt.datetime.now(dt.timezone.utc))[0] == pg.EXIT_OK
    s = FakeSession()
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_REFUSED and "needs a re-approved manifest with 'continuation of run 1'" in out
    assert s.calls == []
    m2 = write_manifest(repo, extra="cost cap USD 5.00; min MP 0.001; continuation of run 1")
    code, out = run(repo, m2, FakeSession(), capsys, now=dt.datetime.now(dt.timezone.utc) + dt.timedelta(seconds=5))
    assert code == pg.EXIT_OK and "continuation of run 1 declared" in out
    assert runlog(repo).startswith("=== RUNLOG PS-MAIN-M-0001 run 2 ===")
    # a second continuation of run 1 is refused (latest spending run is now 2)
    code, out = run(repo, m2, FakeSession(), capsys)
    assert code == pg.EXIT_REFUSED and "continuation of run 2" in out


def test_earlier_run_without_images_does_not_block(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    run(repo, m, FakeSession(gemini=[Resp(500), Resp(500), Resp(500)]), capsys)
    assert "\ngenerated: 0\n" in runlog(repo)
    assert run(repo, m, FakeSession(), capsys)[0] == pg.EXIT_OK


def test_continuation_without_earlier_run_refused(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, extra="cost cap USD 5; min MP 0.001; continuation of run 1")
    code, out = run(repo, m, FakeSession(), capsys)
    assert code == pg.EXIT_REFUSED and "[FAIL] continuation refers to an earlier run" in out


# ---------------------------------------------------------------- budget guard (FND-9)
def test_cost_cap_refuses_before_any_call_when_estimate_exceeds_cap(repo, capsys):
    write_batch(repo, ROWS_2x2)  # 4 × 0.151 = 0.604; +10 % = 0.6644
    m = write_manifest(repo, extra="cost cap USD 0.65; min MP 0.001; imageSize 4K")
    s = FakeSession()
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_REFUSED and "[FAIL] estimate + 10% margin within cost cap" in out and s.calls == []


def test_cost_cap_stops_mid_run_before_exceeding(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, extra="cost cap USD 0.6645; min MP 0.001; imageSize 4K")
    s = FakeSession(gemini=[noimage_resp()])  # a billed response without an image forces one retry
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_STOPPED and "cost cap" in out and "safety margin" in out
    assert s.n_gemini() == 4
    assert len(prov_rows(repo)[0]) == 3
    rl = runlog(repo)
    assert "outcome: STOPPED" in rl and "| 4 | 3 | 1 | 4 |" in rl


def test_client_timeout_counted_as_billed(repo, capsys):
    class ReadTimeout(Exception):
        pass
    write_batch(repo, ONE)
    m = write_manifest(repo)
    s = FakeSession(gemini=[ReadTimeout("read timed out"), image_resp()])
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_OK and "| 0.302 |" in runlog(repo)


def test_connection_error_not_billed(repo, capsys):
    write_batch(repo, ONE)
    m = write_manifest(repo)
    code, _ = run(repo, m, FakeSession(gemini=[ConnectionError("refused"), image_resp()]), capsys)
    assert code == pg.EXIT_OK and "| 0.151 |" in runlog(repo)


# ---------------------------------------------------------------- error / block / size / rate-limit guards
def test_three_consecutive_errors_stop(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession(gemini=[Resp(500, text="internal"), Resp(503, text="unavailable"), Resp(500, text="internal")])
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_STOPPED and "3 consecutive API errors" in out
    assert s.n_gemini() == 3 and counter(repo) == 1000
    assert prov_rows(repo)[0] == []
    assert "| 4 | 0 | 4 | 3 | 0 | 3 | 0 | 0.000 |" in runlog(repo)


def test_errors_reset_after_success(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession(gemini=[Resp(500), Resp(500), image_resp(), Resp(500), Resp(500), image_resp()])
    code, _ = run(repo, m, s, capsys)
    assert code == pg.EXIT_OK and s.n_gemini() == 8


@pytest.mark.parametrize("resp", [Resp(429, text="quota"), Resp(400, text='{"status": "RESOURCE_EXHAUSTED"}')])
def test_gemini_rate_limit_stops_immediately(repo, capsys, resp):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession(gemini=[resp, image_resp()])
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_STOPPED and "rate limit" in out and s.n_gemini() == 1


def test_drive_rate_limit_stops_with_row(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession(put_script=[Resp(429, text="rateLimitExceeded")])
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_STOPPED and "Drive rate limit" in out
    rows = prov_rows(repo)[0]
    assert len(rows) == 1 and rows[0]["drive_file_id"] == "UPLOAD-FAILED"


def test_one_block_in_first_five_does_not_stop(repo, capsys):
    write_batch(repo, [["S01", "a", "p", "", "", "1:1", "5", "no"]])
    m = write_manifest(repo)
    s = FakeSession(gemini=[blocked_resp()] + [image_resp()] * 4)
    code, _ = run(repo, m, s, capsys)
    assert code == pg.EXIT_GAPS
    assert "COMPLETE-WITH-GAPS" in runlog(repo) and "| S01 | a | 5 | 4 | 1 |" in runlog(repo)


def test_two_blocks_in_first_five_stop(repo, capsys):
    write_batch(repo, [["S01", "a", "p", "", "", "1:1", "8", "no"]])
    m = write_manifest(repo)
    s = FakeSession(gemini=[blocked_resp(), image_resp(), blocked_resp(), image_resp(), image_resp()])
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_STOPPED and "safety block rate 2/5" in out and s.n_gemini() == 5


def test_undersize_stop_on_first_images(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, extra="cost cap USD 5; imageSize 4K")  # default min MP 4.0
    s = FakeSession(gemini=[image_resp(1024, 576)])
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_STOPPED and "under-size" in out
    rows = prov_rows(repo)[0]
    assert len(rows) == 1 and rows[0]["mp"] == "0.59" and "below min MP" in rows[0]["notes"]
    assert s.n_gemini() == 1


def test_large_enough_image_passes_default_min_mp(repo, capsys):
    write_batch(repo, ONE)
    m = write_manifest(repo, extra="cost cap USD 5; imageSize 4K")
    assert run(repo, m, FakeSession(gemini=[image_resp(2048, 2048)]), capsys)[0] == pg.EXIT_OK


# ---------------------------------------------------------------- Gemini response parsing (FND-5a, FND-10)
def test_thought_images_skipped_last_final_image_kept(repo, capsys):
    write_batch(repo, ONE)
    m = write_manifest(repo)
    b = lambda w, h: base64.b64encode(png(w, h)).decode()
    r = Resp(200, {"candidates": [{"content": {"parts": [
        {"thought": True, "inlineData": {"mimeType": "image/png", "data": b(32, 32)}},
        {"inlineData": {"mimeType": "image/png", "data": b(48, 48)}},
        {"inlineData": {"mimeType": "image/png", "data": b(64, 64)}}]}, "finishReason": "STOP"}]})
    assert run(repo, m, FakeSession(gemini=[r]), capsys)[0] == pg.EXIT_OK
    row = prov_rows(repo)[0][0]
    assert (row["width"], row["height"]) == ("64", "64")
    assert "1 thought image part(s) skipped" in row["notes"] and "2 image parts returned; last kept" in row["notes"]


def test_only_thought_image_is_noimage(repo, capsys):
    write_batch(repo, ONE)
    m = write_manifest(repo)
    r = Resp(200, {"candidates": [{"content": {"parts": [
        {"thought": True, "inlineData": {"mimeType": "image/png", "data": base64.b64encode(png(8, 8)).decode()}}]}}]})
    code, _ = run(repo, m, FakeSession(gemini=[r, image_resp()]), capsys)
    assert code == pg.EXIT_OK and "| 1 | 1 | 0 | 2 | 0 | 0 | 1 |" in runlog(repo)


@pytest.mark.parametrize("bad", [Resp(200, [{"x": 1}]), Resp(200, None, text="<html>"), Resp(200, {"candidates": "x"})])
def test_malformed_gemini_200_is_billed_error_not_crash(repo, capsys, bad):
    write_batch(repo, ONE)
    m = write_manifest(repo)
    code, _ = run(repo, m, FakeSession(gemini=[bad, image_resp()]), capsys)
    assert code == pg.EXIT_OK and "| 1 | 1 | 0 | 2 | 0 | 1 | 0 | 0.302 |" in runlog(repo)


# ---------------------------------------------------------------- Drive (FND-1, FND-5a, DR-0060)
def test_token_refreshed_before_expiry(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    t = [0.0]

    def clock():
        t[0] += 1000.0  # every Drive call advances 1000 s: the token (3599 s) must be renewed mid-run
        return t[0]

    s = FakeSession()
    code, _ = run(repo, m, s, capsys, clock=clock)
    assert code == pg.EXIT_OK and s.refreshes >= 3
    assert len({a for a in s.tokens_seen}) == s.refreshes  # each refreshed token was actually used


def test_401_refreshes_once_and_retries_put(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession(put_script=[Resp(401, {"error": {"code": 401}})])
    code, _ = run(repo, m, s, capsys)
    assert code == pg.EXIT_OK and s.refreshes == 2 and s.n_files == 4
    assert [r["drive_file_id"] for r in prov_rows(repo)[0]][0] == "drive-file-1"


def test_repeated_401_halts_with_row(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession(put_script=[Resp(401), Resp(401)])
    code, _ = run(repo, m, s, capsys)
    assert code == pg.EXIT_UNEXPECTED and prov_rows(repo)[0][0]["drive_file_id"] == "UPLOAD-FAILED"


def test_resumable_session_restarted_when_invalidated(repo, capsys):
    write_batch(repo, ONE)
    m = write_manifest(repo)
    s = FakeSession(put_script=[Resp(404, text="session expired")])
    code, _ = run(repo, m, s, capsys)
    inits = [u for mm, u, _ in s.calls if mm == "post" and "/upload/" in u]
    assert code == pg.EXIT_OK and len(inits) == 2 and prov_rows(repo)[0][0]["drive_file_id"] == "drive-file-1"


def test_drive_upload_failure_halts_and_keeps_row(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    code, out = run(repo, m, FakeSession(upload_fail=True), capsys)
    assert code == pg.EXIT_UNEXPECTED and "HALTED" in out
    rows = prov_rows(repo)[0]
    assert len(rows) == 1 and rows[0]["drive_file_id"] == "UPLOAD-FAILED" and counter(repo) == 1001


def test_drive_non_json_upload_response_keeps_row(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession(put_script=[Resp(200, None, text="<html>ok</html>")])
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_UNEXPECTED and "not a JSON object" in out
    rows = prov_rows(repo)[0]
    assert len(rows) == 1 and rows[0]["drive_file_id"] == "UPLOAD-FAILED" and rows[0]["asset_id"] == "PS-MAIN-A-1001"


def test_interrupt_during_upload_writes_unknown_row(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)

    class S(FakeSession):
        def put(self, url, **kw):
            raise KeyboardInterrupt

    code, out = run(repo, m, S(), capsys)
    assert code == pg.EXIT_UNEXPECTED and "CANCELLED" in out
    row = prov_rows(repo)[0][0]
    assert row["drive_file_id"] == "UNKNOWN" and "interrupted during upload" in row["notes"]


def test_generated_folder_created_in_root_when_none(repo, capsys):
    write_batch(repo, ONE)
    m = write_manifest(repo)
    s = FakeSession(gen_folders=0)
    assert run(repo, m, s, capsys)[0] == pg.EXIT_OK
    assert s.created[0] == {"name": "01-generated", "mimeType": "application/vnd.google-apps.folder"}  # no parents → root
    assert s.created[1]["parents"] == ["folder-01-generated"]
    assert "created in My Drive root" in runlog(repo)


def test_two_generated_folders_halt_before_spending(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession(gen_folders=2)
    code, _ = run(repo, m, s, capsys)
    assert code == pg.EXIT_UNEXPECTED and s.n_gemini() == 0


def test_configured_generated_folder_id_is_checked(repo, capsys):
    write_batch(repo, ONE)
    m = write_manifest(repo)
    cfg = fixture_config("cfg-folder")

    def get(url, kw):
        assert url.endswith("/files/cfg-folder")
        return Resp(200, {"id": "cfg-folder", "mimeType": "application/vnd.google-apps.folder", "trashed": False})

    s = FakeSession(drive_get=get)
    assert run(repo, m, s, capsys, config=cfg)[0] == pg.EXIT_OK
    assert s.created[0]["parents"] == ["cfg-folder"] and "cfg-folder (configured)" in runlog(repo)

    def trashed(url, kw):
        return Resp(200, {"id": "cfg-folder", "mimeType": "application/vnd.google-apps.folder", "trashed": True})

    m2 = write_manifest(repo, mid="PS-MAIN-M-0002")
    s2 = FakeSession(drive_get=trashed)
    assert run(repo, m2, s2, capsys, config=cfg)[0] == pg.EXIT_UNEXPECTED and s2.n_gemini() == 0


# ---------------------------------------------------------------- negative prompt merge
def test_negative_prompt_merge_unit():
    assert pg.build_prompt("A lemon", "text, logos.") == ("A lemon. Avoid: text, logos.", "Avoid: text, logos.")
    assert pg.build_prompt("A lemon.", " watermark ") == ("A lemon. Avoid: watermark.", "Avoid: watermark.")
    assert pg.build_prompt("A lemon", "") == ("A lemon", "")


def test_negative_prompt_sent_and_recorded(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession()
    assert run(repo, m, s, capsys)[0] == pg.EXIT_OK
    sent = s.gemini_bodies[0]["contents"][0]["parts"][0]["text"]
    assert sent == "A lemon on a blue plate, studio light. Avoid: text, logos, watermark."
    gc = s.gemini_bodies[0]["generationConfig"]
    assert gc["responseModalities"] == ["IMAGE"] and gc["imageConfig"] == {"aspectRatio": "16:9", "imageSize": "4K"}
    assert gc["seed"] == 42 and "seed" not in s.gemini_bodies[2]["generationConfig"]
    rows = prov_rows(repo)[0]
    assert rows[0]["prompt_sent"] == sent and rows[0]["negative_prompt_sent"] == "Avoid: text, logos, watermark."
    assert rows[2]["prompt_sent"] == "Vertical farm interior under LED light. Avoid: people."
    assert s.gemini_bodies[0] == s.gemini_bodies[1]  # never altered mid-run


# ---------------------------------------------------------------- secrets (FND-5b)
def test_redactor_patterns_and_escaped_forms():
    r = pg.Redactor()
    r.add("gk-test-SECRET-with\nnewline")
    key_like = "AIza" + "B" * 35
    msg = (f"GET https://x/m:generateContent?key={key_like}&alt=json x-goog-api-key: abc123 "
           f"Authorization: Bearer abc.def {{\"refresh_token\": \"zzz\"}} "
           f"InvalidHeader: ('x-goog-api-key', 'gk-test-SECRET-with\\nnewline')")
    out = r(msg)
    for leak in (key_like, "abc123", "abc.def", "zzz", "gk-test-SECRET-with"):
        assert leak not in out


def test_secret_with_trailing_newline_is_stripped_and_used(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    env = dict(SECRETS)
    env["GEMINI_API_KEY"] = SECRETS["GEMINI_API_KEY"] + "\n"
    s = FakeSession()
    code, out = run(repo, m, s, capsys, env=env)
    assert code == pg.EXIT_OK
    hdr = [kw["headers"]["x-goog-api-key"] for mm, u, kw in s.calls if "generativelanguage" in u][0]
    assert hdr == SECRETS["GEMINI_API_KEY"]


def test_secret_with_internal_whitespace_refused(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    env = dict(SECRETS)
    env["GDRIVE_CLIENT_SECRET"] = "csec-test SECRET"
    s = FakeSession()
    code, out = run(repo, m, s, capsys, env=env)
    assert code == pg.EXIT_REFUSED and "GDRIVE_CLIENT_SECRET contains whitespace" in out and s.calls == []
    assert "csec-test SECRET" not in out


def test_secret_redaction_in_logs_and_files(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    leak = (f"bad key {SECRETS['GEMINI_API_KEY']} at https://generativelanguage.googleapis.com/x?key="
            f"{SECRETS['GEMINI_API_KEY']} token {ACCESS_TOKEN}-1 {repr(SECRETS['GDRIVE_CLIENT_SECRET'])}")
    s = FakeSession(gemini=[Resp(400, text=leak), ConnectionError("conn to ?key=" + SECRETS["GEMINI_API_KEY"]),
                            Resp(401, text=leak)])
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_STOPPED and "[REDACTED]" in out
    _, prov = prov_rows(repo)
    assert_no_secrets(out, runlog(repo), prov.read_text())
    for _, u, _ in s.calls:
        assert SECRETS["GEMINI_API_KEY"] not in u


# ---------------------------------------------------------------- counter
def test_counter_never_reuses_numbers(repo, capsys):
    c = pg.AssetCounter(repo / "tools/state/ps-main-asset-counter.txt", "PS-MAIN", [repo / "registers"])
    assert c.peek(2) == ["PS-MAIN-A-1001", "PS-MAIN-A-1002"]
    assert counter(repo) == 1000  # peek (dry run) does not consume
    assert (c.allocate(), c.allocate()) == ("PS-MAIN-A-1001", "PS-MAIN-A-1002") and counter(repo) == 1002
    (repo / "registers/REGISTRY.md").write_text("| PS-MAIN-A-1010 | image |\n")
    c2 = pg.AssetCounter(repo / "tools/state/ps-main-asset-counter.txt", "PS-MAIN", [repo / "registers"])
    assert c2.allocate() == "PS-MAIN-A-1011"
    write_batch(repo, ROWS_2x2)
    run(repo, write_manifest(repo), FakeSession(), capsys)
    first = [r["asset_id"] for r in prov_rows(repo)[0]]
    run(repo, write_manifest(repo, mid="PS-MAIN-M-0002"), FakeSession(), capsys)
    second = [r["asset_id"] for r in prov_rows(repo, "PS-MAIN-M-0002")[0]]
    assert first == ["PS-MAIN-A-1012", "PS-MAIN-A-1013", "PS-MAIN-A-1014", "PS-MAIN-A-1015"]
    assert second == ["PS-MAIN-A-1016", "PS-MAIN-A-1017", "PS-MAIN-A-1018", "PS-MAIN-A-1019"]
    assert counter(repo) == 1019


def test_failed_attempts_do_not_consume_numbers(repo, capsys):
    write_batch(repo, ONE)
    m = write_manifest(repo)
    run(repo, m, FakeSession(gemini=[Resp(500), image_resp()]), capsys)
    assert [r["asset_id"] for r in prov_rows(repo)[0]] == ["PS-MAIN-A-1001"] and counter(repo) == 1001


# ---------------------------------------------------------------- dry run, checksum parity (AC3)
def test_dry_run_on_samples_makes_no_calls(capsys):
    s = FakeSession()
    before = (REPO / "tools/state/ps-main-asset-counter.txt").read_text()
    code = pg.main(["--dry-run", "tools/samples/PS-MAIN-M-0000__sample-generation-manifest__r1.md"],
                   session=s, env={}, repo_root=REPO)
    out = capsys.readouterr().out
    assert code == pg.EXIT_OK, out
    assert s.calls == []
    for needle in ["rows: 3", "images planned: 5", "estimated cost USD 0.755", "drive path: 01-generated",
                   "/ PS-MAIN-M-0000-run1-", "_s01-va-i1.<ext>", "_s03-vb-i1.<ext>", "all checks PASS",
                   "approval timestamp missing"]:
        assert needle in out
    assert (REPO / "tools/state/ps-main-asset-counter.txt").read_text() == before


def test_sample_manifest_cannot_run_for_real(capsys):
    s = FakeSession()
    code = pg.main(["tools/samples/PS-MAIN-M-0000__sample-generation-manifest__r1.md"], session=s,
                   env=dict(SECRETS), repo_root=REPO)
    assert code == pg.EXIT_REFUSED and s.calls == []


def test_checksum_identical_to_kit():
    f = "tools/samples/PS-MAIN-M-0000__sample-generation-manifest__r1.md"
    kit = subprocess.run([sys.executable, "tools/kit.py", "checksum", f], cwd=REPO, capture_output=True,
                         text=True, check=True).stdout.strip()
    assert kit == pg.manifest_checksum((REPO / f).read_text(encoding="utf-8"))
    assert pg.parse_manifest(REPO / f).checksum_declared == kit


# ---------------------------------------------------------------- workflow (AC5, FND-2, FND-11)
def test_workflow_yaml():
    raw = (REPO / ".github/workflows/ps-generate.yml").read_text()
    wf = yaml.safe_load(raw)
    on = wf.get("on", wf.get(True))
    assert list(on) == ["workflow_dispatch"]
    assert on["workflow_dispatch"]["inputs"]["manifest"]["required"] is True
    assert wf["permissions"] == {"contents": "write"}
    assert wf["concurrency"]["group"] and wf["concurrency"]["cancel-in-progress"] is False
    assert set(re.findall(r"secrets\.([A-Z_]+)", raw)) == {
        "GEMINI_API_KEY", "GDRIVE_CLIENT_ID", "GDRIVE_CLIENT_SECRET", "GDRIVE_REFRESH_TOKEN"}
    steps = wf["jobs"]["generate"]["steps"]
    co = steps[0]
    assert co["uses"].startswith("actions/checkout@") and co["with"]["ref"] == "main"
    assert co["with"]["persist-credentials"] is False
    runs = [st.get("run", "") for st in steps]
    i_pre = next(i for i, r in enumerate(runs) if "ps_generate.py --dry-run --strict" in r)
    i_gen = next(i for i, st in enumerate(steps) if st.get("id") == "gen")
    assert i_pre < i_gen and "if" not in steps[i_gen]
    assert "${{ inputs.manifest }}" not in "".join(runs)
    token_steps = [st.get("name") for st in steps if "github.token" in json.dumps(st.get("env", {}))]
    assert token_steps == ["Commit RUNLOG, provenance and asset counter to main"]
    commit = next(st["run"] for st in steps if st.get("name", "").startswith("Commit"))
    assert "git rebase --abort" in commit and "origin_counter" in commit and "NOTHING PUSHED" in commit


# ---------------------------------------------------------------- OAuth helper (DR-0060, FND-15)
def test_oauth_consent_url_uses_drive_file_scope():
    url = oauth.consent_url("cid-1")
    for part in ["client_id=cid-1", "redirect_uri=http%3A%2F%2Flocalhost", "access_type=offline", "prompt=consent",
                 "response_type=code", "scope=https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fdrive.file"]:
        assert part in url


class OAuthSession:
    def __init__(self, folders):
        self.posts, self.folders = [], folders

    def post(self, url, **kw):
        self.posts.append((url, kw))
        if url.endswith("/token"):
            return Resp(200, {"refresh_token": SECRETS["GDRIVE_REFRESH_TOKEN"], "access_token": ACCESS_TOKEN})
        return Resp(200, {"id": "new-gen-folder"})

    def get(self, url, **kw):
        assert kw["headers"]["Authorization"] == f"Bearer {ACCESS_TOKEN}"
        return Resp(200, {"files": self.folders})


@pytest.mark.parametrize("folders,expect", [([{"id": "gen-1", "name": "01-generated"}], "gen-1 (found)"),
                                            ([], "new-gen-folder (created in My Drive root)")])
def test_oauth_exchange_pipes_token_to_gh_and_ensures_folder(capsys, folders, expect):
    calls = []

    def fake_run(cmd, input=None, text=None, capture_output=None):
        calls.append((cmd, input))
        return subprocess.CompletedProcess(cmd, 0, "", "")

    answers = iter(["http://localhost/?code=4%2Fcode-xyz&scope=drive.file", SECRETS["GDRIVE_CLIENT_SECRET"]])
    sess = OAuthSession(folders)
    code = oauth.main(["exchange", "--client-id", "cid-1", "--repo", "o/r", "--verify"], session=sess,
                      run=fake_run, ask=lambda prompt: next(answers), env={})
    out = capsys.readouterr().out
    assert code == 0
    assert calls == [(["gh", "secret", "set", "GDRIVE_REFRESH_TOKEN", "--repo", "o/r"], SECRETS["GDRIVE_REFRESH_TOKEN"])]
    assert sess.posts[0][1]["data"]["code"] == "4/code-xyz"
    assert expect in out
    assert_no_secrets(out)


def test_oauth_gh_failure_stderr_is_redacted():
    def fake_run(cmd, input=None, text=None, capture_output=None):
        return subprocess.CompletedProcess(cmd, 1, "", f"error: could not set {input} for repo")

    r = pg.Redactor()
    r.add(SECRETS["GDRIVE_REFRESH_TOKEN"])
    with pytest.raises(SystemExit) as e:
        oauth.set_secret(SECRETS["GDRIVE_REFRESH_TOKEN"], "o/r", r, run=fake_run)
    msg = str(e.value)
    assert "could not set [REDACTED] for repo" in msg and SECRETS["GDRIVE_REFRESH_TOKEN"] not in msg


def test_oauth_exchange_without_refresh_token_fails():
    class S:
        def post(self, url, **kw):
            return Resp(200, {"access_token": ACCESS_TOKEN})

    with pytest.raises(SystemExit) as e:
        oauth.exchange(S(), "https://t", "cid", "sec", "code")
    assert "no refresh token" in str(e.value) and ACCESS_TOKEN not in str(e.value)


def test_sockets_are_blocked():
    import socket
    with pytest.raises(RuntimeError):
        socket.create_connection(("example.com", 443))


# ================================================================ PS-MAIN-T-0015 r3
# ---------------------------------------------------------------- FND-N3: approvals grammar, single-token gate
@pytest.mark.parametrize("line,ok", [
    ("approvals: APPROVED ORCH-PS-MAIN 2026-11-15T21:00Z", True),
    ("approvals: APPROVED Principal 2026-11-15T21:00:30Z", True),
    ("approvals:APPROVED  ORCH-PS-MAIN   2026-11-15T21:00Z  ", True),
    ("approvals: pending — to be APPROVED ORCH-PS-MAIN 2026-11-15T21:00Z", False),
    ("approvals: pending — to be APPROVED by ORCH-PS-MAIN after A1", False),
    ("approvals: APPROVED ORCH-PS-MAIN 2026-11-15T21:00Z (see chat)", False),
    ("approvals: APPROVED by ORCH-PS-MAIN 2026-11-15T21:00Z", False),
    ("approvals: APPROVED ORCH-PS-MAIN, 2026-11-15T21:00Z", False),
    ("approvals: APPROVED ORCH-PS-MAIN 2026-11-15T21:00Z Principal 2026-11-15T21:00Z", False),
    ("approvals: approved ORCH-PS-MAIN 2026-11-15T21:00Z", False),
    ("approvals: APPROVED principal 2026-11-15T21:00Z", False),
    ("approvals: APPROVED ORCH-WP-ALPHA 2026-11-15T21:00Z", False),
    ("approvals: APPROVED ORCH-PS-MAIN 2026-11-15T21:00", False),
    ("approvals: APPROVED ORCH-PS-MAIN 2026-11-15 21:00Z", False),
    ("approvals: NOT APPROVED ORCH-PS-MAIN 2026-11-15T21:00Z", False),
])
def test_approvals_grammar_exact(line, ok):
    full, _ = pg.approvals_grammar("PS-MAIN")
    # literally the brief's FND-N3 pattern
    assert full.pattern == r"^approvals:\s*APPROVED\s+(ORCH-PS-MAIN|Principal)\s+\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?Z\s*$"
    assert bool(full.match(line.strip())) is ok


@pytest.mark.parametrize("approvals", [f"pending — to be APPROVED ORCH-PS-MAIN {stamp()}",
                                       "pending — to be APPROVED by ORCH-PS-MAIN after A1"])
def test_refuses_pending_to_be_approved_in_every_mode(repo, capsys, approvals):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, approvals=approvals)
    for args in ((), ("--dry-run", "--strict"), ("--dry-run",)):
        s = FakeSession()
        code, out = run(repo, m, s, capsys, extra_args=args)
        assert code == pg.EXIT_REFUSED and "[FAIL] approvals: APPROVED" in out and "not in the exact form" in out
        assert s.calls == [] and counter(repo) == 1000


def test_trailing_text_refused_for_real_but_only_warned_in_plain_dry_run(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, approvals=f"APPROVED ORCH-PS-MAIN {stamp()} (relayed in chat)")
    s = FakeSession()
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_REFUSED and "[FAIL] approvals: APPROVED" in out and s.calls == []
    code, out = run(repo, m, FakeSession(), capsys, extra_args=("--dry-run", "--strict"))
    assert code == pg.EXIT_REFUSED
    code, out = run(repo, m, FakeSession(), capsys, extra_args=("--dry-run",))
    assert code == pg.EXIT_OK and "approvals line is not in the exact form" in out and "a real run will refuse" in out


@pytest.mark.parametrize("gate,needle", [("ORCH | PRINCIPAL", "exactly one token"),
                                         ("ORCH PRINCIPAL", "exactly one token"),
                                         ("ORCH|PRINCIPAL", "R1 needs ORCH or PRINCIPAL"),
                                         ("orch", "R1 needs ORCH or PRINCIPAL"),
                                         ("", "gate missing")])
def test_gate_must_be_a_single_token_in_every_mode(repo, capsys, gate, needle):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, gate=gate)
    for args in ((), ("--dry-run", "--strict"), ("--dry-run",)):
        s = FakeSession()
        code, out = run(repo, m, s, capsys, extra_args=args)
        assert code == pg.EXIT_REFUSED and "[FAIL] gate and approver match" in out and needle in out
        assert s.calls == []


def test_conflicting_gates_refused(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    p = repo / m
    p.write_text(p.read_text().replace("objective: test run", "objective: test run   gate: PRINCIPAL"))
    p.write_text(p.read_text().replace(pg.parse_manifest(p).checksum_declared, pg.manifest_checksum(p.read_text())))
    code, out = run(repo, m, FakeSession(), capsys)
    assert code == pg.EXIT_REFUSED and "gate: conflicting values" in out


def test_principal_gate_with_seconds_runs(repo, capsys):
    write_batch(repo, ONE)
    t = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
    m = write_manifest(repo, gate="PRINCIPAL", approvals=f"APPROVED Principal {t}")
    code, out = run(repo, m, FakeSession(), capsys)
    assert code == pg.EXIT_OK and "[PASS] gate and approver match (L5§3.1) — gate PRINCIPAL → approver 'Principal' named" in out


# ---------------------------------------------------------------- FND-N4: P-OPS§5 RUNLOG fields
def _field(rl, name):
    mm = re.search(rf"^- {re.escape(name)}: (.*)$", rl, re.M)
    assert mm, f"RUNLOG lacks '- {name}:'"
    return mm.group(1)


def test_runlog_has_pops_fields_on_complete_run(repo, capsys, monkeypatch):
    monkeypatch.setattr(pg, "code_version", lambda root: "abc123def456")
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    monkeypatch.setenv("RUNNER_OS", "Linux")
    monkeypatch.setenv("RUNNER_ARCH", "X64")
    monkeypatch.setenv("GITHUB_REPOSITORY", "o/r")
    monkeypatch.setenv("GITHUB_RUN_ID", "99")
    write_batch(repo, ROWS_2x2)
    assert run(repo, write_manifest(repo), FakeSession(), capsys)[0] == pg.EXIT_OK
    rl = runlog(repo)
    _, prov = prov_rows(repo)
    assert "## Run (P-OPS§5)" in rl
    assert re.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z · ended: \d{4}-", _field(rl, "started"))
    assert _field(rl, "environment").startswith("GitHub Actions runner Linux/X64 · workflow https://github.com/o/r/actions/runs/99")
    assert _field(rl, "operator model").startswith("tools/ps_generate.py@abc123def456")
    assert f"provenance CSV {prov.name} is the per-action table" in _field(rl, "per action")
    assert _field(rl, "canary verdict").startswith(
        "PASS — first 3 images ≥ min MP 0.001 (PS-MAIN-A-1001 0.002 MP, PS-MAIN-A-1002 0.002 MP, PS-MAIN-A-1003")
    assert _field(rl, "totals").startswith("ok 4 / failed 0 / skipped 0 (of 4 planned slots")
    assert _field(rl, "deviations") == "none"
    assert _field(rl, "halted") == "no"
    assert _field(rl, "rollback performed").startswith("no (")


def test_runlog_pops_fields_when_halted_name_state_left_in(repo, capsys):
    write_batch(repo, ROWS_2x2)
    assert run(repo, write_manifest(repo), FakeSession(upload_fail=True), capsys)[0] == pg.EXIT_UNEXPECTED
    rl = runlog(repo)
    run_id = prov_rows(repo)[0][0]["run_id"]
    halted = _field(rl, "halted")
    assert halted.startswith("yes — HALTED: Drive upload failed")
    assert f"state left in: Drive run folder ID folder-{run_id} · last asset ID PS-MAIN-A-1001" in halted
    assert _field(rl, "totals").startswith("ok 0 / failed 1 / skipped 3 (of 4")
    dev = _field(rl, "deviations")
    assert "4 of 4 planned slots without a stored image" in dev and "1 image(s) generated but not confirmed stored" in dev
    assert "run ended HALTED" in dev
    assert _field(rl, "environment").startswith("local (")
    assert "| S01 | a | 1 | 1 | upload-failed | PS-MAIN-A-1001 generated but not confirmed stored (UPLOAD-FAILED) |" in rl


def test_runlog_halted_before_any_allocation(repo, capsys):
    write_batch(repo, ROWS_2x2)
    s = FakeSession(gemini=[Resp(500), Resp(500), Resp(500)])
    assert run(repo, write_manifest(repo), s, capsys)[0] == pg.EXIT_STOPPED
    rl = runlog(repo)
    assert _field(rl, "halted").startswith("yes — STOPPED: 3 consecutive API errors")
    assert "last asset ID none allocated" in _field(rl, "halted")
    assert _field(rl, "canary verdict").startswith("NOT REACHED")
    assert _field(rl, "totals").startswith("ok 0 / failed 0 / skipped 4")


def test_canary_verdict_fail_and_incomplete(repo, capsys):
    write_batch(repo, ROWS_2x2)
    run(repo, write_manifest(repo, extra="cost cap USD 5; imageSize 4K"), FakeSession(gemini=[image_resp(1024, 576)]), capsys)
    assert _field(runlog(repo), "canary verdict").startswith("FAIL — below min MP 4.0: PS-MAIN-A-1001")
    assert "1 image(s) below min MP 4.0" in _field(runlog(repo), "deviations")
    m2 = write_manifest(repo, mid="PS-MAIN-M-0002")
    run(repo, m2, FakeSession(gemini=[image_resp(), Resp(500), Resp(500), Resp(500)]), capsys)
    rl = runlog(repo, "PS-MAIN-M-0002")
    assert _field(rl, "canary verdict").startswith("INCOMPLETE — 1 of first 3 images checked")
    assert _field(rl, "totals").startswith("ok 1 / failed 0 / skipped 3")


def test_canary_verdict_pass_for_batch_smaller_than_three(repo, capsys):
    write_batch(repo, ONE)
    run(repo, write_manifest(repo), FakeSession(), capsys)
    assert _field(runlog(repo), "canary verdict").startswith("PASS — first 1 images")


def test_code_version_reads_git_or_unknown(tmp_path):
    assert pg.code_version(tmp_path / "not-a-repo") == "unknown"
    v = pg.code_version(REPO)
    assert v == "unknown" or re.fullmatch(r"[0-9a-f]{12}", v)


# ---------------------------------------------------------------- FND-N5: generated vs stored
def _table_rows(rl, header_start):
    lines = rl.splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith(header_start))
    out = []
    for l in lines[i + 2:]:
        if not l.startswith("|"):
            break
        out.append([c.strip() for c in l.strip("|").split("|")])
    return out


def test_generated_and_stored_counted_separately_on_upload_failure(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    assert run(repo, m, FakeSession(upload_fail=True), capsys)[0] == pg.EXIT_UNEXPECTED
    rl = runlog(repo)
    assert "\ngenerated: 1\nstored: 0\n" in rl
    assert "| 4 | 1 | 4 | 1 | 0 | 0 | 0 | 0.151 | 5.00 | 0 |" in rl  # unfilled = planned − stored
    per_row = _table_rows(rl, "| shot ID | variant | planned | generated | blocked | stored |")
    assert per_row[0] == ["S01", "a", "2", "1", "0", "0"]
    assert sum(int(r[3]) for r in per_row) == 1 and sum(int(r[5]) for r in per_row) == 0
    # prior-run check keeps using `generated` (a paid image exists): a second run is refused
    s = FakeSession()
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_REFUSED and "needs a re-approved manifest with 'continuation of run 1'" in out
    assert s.calls == []


@pytest.mark.parametrize("session_kw,code", [({}, pg.EXIT_OK),
                                             ({"gemini": [blocked_resp()] + [image_resp()] * 3}, pg.EXIT_GAPS),
                                             ({"put_script": [Resp(200, None, text="<html>")]}, pg.EXIT_UNEXPECTED)])
def test_per_row_table_and_totals_agree(repo, capsys, session_kw, code):
    write_batch(repo, ROWS_2x2)
    assert run(repo, write_manifest(repo), FakeSession(**session_kw), capsys)[0] == code
    rl = runlog(repo)
    counts = _table_rows(rl, "| planned | generated | unfilled |")[0]
    per_row = _table_rows(rl, "| shot ID | variant | planned |")
    planned, generated, unfilled, blocked, stored = (int(counts[i]) for i in (0, 1, 2, 4, 9))
    assert planned == sum(int(r[2]) for r in per_row)
    assert generated == sum(int(r[3]) for r in per_row) == int(re.search(r"^generated: (\d+)$", rl, re.M).group(1))
    assert blocked == sum(int(r[4]) for r in per_row)
    assert stored == sum(int(r[5]) for r in per_row) == int(re.search(r"^stored: (\d+)$", rl, re.M).group(1))
    assert unfilled == planned - stored
    rows = prov_rows(repo)[0]
    assert len(rows) == generated  # one provenance row per generated (paid) image
    assert stored == sum(1 for r in rows if r["drive_file_id"] not in ("UPLOAD-FAILED", "UNKNOWN"))


# ---------------------------------------------------------------- FND-N1: counter scan scope
def test_counter_scan_ignores_documents(repo, capsys):
    (repo / "registers/REGISTRY.md").write_text("| PS-MAIN-A-5000 | example |\n")
    docs = repo / "projects/PS-MAIN/outputs"
    docs.mkdir(parents=True)
    (docs / "PS-MAIN-T-0099__output-report__r1.md").write_text("e.g. PS-MAIN-A-4000 and PS-MAIN-A-1500\n")
    (repo / "projects/PS-MAIN/runs/PS-MAIN-T-0005__notes__2026-11-14.md").write_text("PS-MAIN-A-3000\n")
    write_batch(repo, ONE)
    assert run(repo, write_manifest(repo), FakeSession(), capsys)[0] == pg.EXIT_OK
    assert prov_rows(repo)[0][0]["asset_id"] == "PS-MAIN-A-1001"


def test_counter_scan_sees_provenance_and_state(repo, capsys):
    cfg = fixture_config()
    runs = repo / "projects/PS-MAIN/runs"
    (runs / "PS-MAIN-M-0007__run-1-20261101T000000Z-provenance__r1.csv").write_text("asset_id\nPS-MAIN-A-1500\n")
    c = pg.AssetCounter(repo / "tools/state/ps-main-asset-counter.txt", "PS-MAIN",
                        scan_globs=cfg["paths"]["id_scan_globs"], root=repo)
    assert c.peek(1) == ["PS-MAIN-A-1501"]
    (repo / "tools/state/handover.txt").write_text("last used PS-MAIN-A-1600\n")
    c = pg.AssetCounter(repo / "tools/state/ps-main-asset-counter.txt", "PS-MAIN",
                        scan_globs=cfg["paths"]["id_scan_globs"], root=repo)
    assert c.peek(1) == ["PS-MAIN-A-1601"]
    assert [p.relative_to(repo).as_posix() for p in c.scanned_files()] == [
        "projects/PS-MAIN/runs/PS-MAIN-M-0007__run-1-20261101T000000Z-provenance__r1.csv",
        "tools/state/handover.txt", "tools/state/ps-main-asset-counter.txt"]


def test_shipped_scan_globs_are_limited_to_provenance_and_state():
    assert pg.load_config()["paths"]["id_scan_globs"] == ["projects/PS-MAIN/runs/*provenance*.csv", "tools/state/*"]
    assert "id_scan_dirs" not in pg.load_config()["paths"]


@pytest.mark.parametrize("pat", ["/etc/*", "../x/*.csv"])
def test_counter_scan_globs_must_be_repo_relative(repo, pat):
    c = pg.AssetCounter(repo / "tools/state/ps-main-asset-counter.txt", "PS-MAIN", scan_globs=[pat], root=repo)
    with pytest.raises(pg.Refusal):
        c.peek(1)


# ---------------------------------------------------------------- DR-0075: pinned 01-generated folder
PINNED = "1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW"


def test_shipped_config_pins_generated_folder():
    assert pg.load_config()["drive"]["generated_folder_id"] == PINNED  # DR-0075


def test_pinned_folder_used_without_lookup_or_root_create(repo, capsys):
    write_batch(repo, ONE)
    gets = []

    def get(url, kw):
        gets.append(url)
        assert url.endswith(f"/files/{PINNED}"), url  # no name lookup query
        return Resp(200, {"id": PINNED, "mimeType": "application/vnd.google-apps.folder", "trashed": False})

    s = FakeSession(drive_get=get)
    assert run(repo, write_manifest(repo), s, capsys, config=fixture_config(PINNED))[0] == pg.EXIT_OK
    assert len(gets) == 1
    assert [c["name"] for c in s.created] == [prov_rows(repo)[0][0]["run_id"]]  # only the run folder is created
    assert s.created[0]["parents"] == [PINNED]
    assert f"folder ID: {PINNED} (configured)" in runlog(repo)


def test_pinned_folder_missing_halts_before_spending(repo, capsys):
    write_batch(repo, ROWS_2x2)
    s = FakeSession(drive_get=lambda url, kw: Resp(404, text="File not found"))
    code, out = run(repo, write_manifest(repo), s, capsys, config=fixture_config(PINNED))
    assert code == pg.EXIT_UNEXPECTED and "folder check failed" in out
    assert s.n_gemini() == 0 and s.created == [] and counter(repo) == 1000


def test_dry_run_shows_pinned_folder(repo, capsys):
    write_batch(repo, ONE)
    code, out = run(repo, write_manifest(repo), FakeSession(), capsys, extra_args=("--dry-run",),
                    config=fixture_config(PINNED))
    assert code == pg.EXIT_OK and f"drive path: 01-generated = {PINNED} / PS-MAIN-M-0001-run1-" in out


# ---------------------------------------------------------------- FND-N2: Generate step timeout
def test_generate_step_timeout_leaves_time_for_commit():
    wf = yaml.safe_load((REPO / ".github/workflows/ps-generate.yml").read_text())
    job = wf["jobs"]["generate"]
    steps = job["steps"]
    gen = next(st for st in steps if st.get("id") == "gen")
    assert gen["timeout-minutes"] == 150 and job["timeout-minutes"] == 180
    after = steps[steps.index(gen) + 1:]
    assert [st["name"] for st in after if st.get("name", "").startswith("Commit")]
    for st in after:
        assert st["if"] == "always() && steps.gen.outcome != 'skipped'"
