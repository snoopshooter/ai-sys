"""Tests for tools/ps_generate.py and tools/gdrive_oauth_setup.py (PS-MAIN-T-0012).
All Gemini and Drive HTTP is mocked; no network is used."""
from __future__ import annotations

import base64
import csv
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


def image_resp(w=64, h=36, mime="image/png", version="gemini-3.1-flash-image-001"):
    return Resp(200, {"candidates": [{"content": {"parts": [
        {"text": "here"}, {"inlineData": {"mimeType": mime, "data": base64.b64encode(png(w, h)).decode()}}]},
        "finishReason": "STOP"}], "modelVersion": version})


def blocked_resp():
    return Resp(200, {"candidates": [{"finishReason": "IMAGE_SAFETY"}], "modelVersion": "v"})


def noimage_resp():
    return Resp(200, {"candidates": [{"content": {"parts": [{"text": "sorry"}]}, "finishReason": "STOP"}]})


class FakeSession:
    """Routes Gemini and Drive calls; records every call."""

    def __init__(self, gemini=None, upload_fail=False, gen_folders=1):
        self.gemini = list(gemini or [])
        self.calls = []
        self.gemini_bodies = []
        self.upload_fail = upload_fail
        self.gen_folders = gen_folders
        self.n_files = 0

    def _rec(self, method, url, kw):
        self.calls.append((method, url, kw))

    def post(self, url, **kw):
        self._rec("post", url, kw)
        if "generativelanguage" in url:
            self.gemini_bodies.append(kw["json"])
            nxt = self.gemini.pop(0) if self.gemini else image_resp()
            if isinstance(nxt, Exception):
                raise nxt
            return nxt
        if url.endswith("/token"):
            return Resp(200, {"access_token": ACCESS_TOKEN, "expires_in": 3599})
        if "/upload/drive/v3/files" in url:
            return Resp(200, {}, headers={"Location": "https://upload.example/session/1"})
        if url.endswith("/drive/v3/files"):
            return Resp(200, {"id": "folder-run-1"})
        raise AssertionError(f"unexpected POST {url}")

    def get(self, url, **kw):
        self._rec("get", url, kw)
        if url.endswith("/drive/v3/files"):
            return Resp(200, {"files": [{"id": f"gen-{i}", "name": "01-generated"} for i in range(self.gen_folders)]})
        raise AssertionError(f"unexpected GET {url}")

    def put(self, url, **kw):
        self._rec("put", url, kw)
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


def write_manifest(root: Path, mid="PS-MAIN-M-0001", risk="R1", approvals="APPROVED ORCH-PS-MAIN",
                   extra="cost cap USD 5.00; min MP 0.001; model gemini-3.1-flash-image; imageSize 4K",
                   batch=BATCH_REL, tamper=False, checksum=True):
    text = f"""=== MANIFEST {mid} ===
project / target / environment: PS-MAIN / Gemini + Drive / production   risk: {risk}   gate: ORCH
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
    (tmp_path / "tools/state/ps-main-asset-counter.txt").write_text("0011\n")
    (tmp_path / "registers").mkdir()
    (tmp_path / "registers/REGISTRY.md").write_text("| PS-MAIN-A-0011 | shot lists |\n")
    (tmp_path / "projects/PS-MAIN/runs").mkdir(parents=True)
    return tmp_path


ROWS_2x2 = [
    ["S01", "a", "A lemon on a blue plate, studio light", "text, logos, watermark", "seed=42", "16:9", "2", "yes"],
    ["S02", "b", "Vertical farm interior under LED light.", "people", "", "3:2", "2", "no"],
]


def run(repo, manifest, session, capsys=None, extra_args=()):
    code = pg.main([*extra_args, manifest], session=session, env=dict(SECRETS), repo_root=repo,
                   sleep=lambda s: None)
    out = capsys.readouterr().out if capsys else ""
    return code, out


def prov_rows(repo):
    files = list((repo / "projects/PS-MAIN/runs").glob("*provenance__r1.csv"))
    assert len(files) == 1
    with files[0].open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh)), files[0]


def summary(repo):
    files = list((repo / "projects/PS-MAIN/runs").glob("*summary__r1.md"))
    assert len(files) == 1
    return files[0].read_text(encoding="utf-8")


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
                "datetime_utc", "run_id", "manifest_id", "cost_estimate_usd", "drive_file_id", "post_processing"]:
        assert col in rows[0]
    assert [r["asset_id"] for r in rows] == ["PS-MAIN-A-0012", "PS-MAIN-A-0013", "PS-MAIN-A-0014", "PS-MAIN-A-0015"]
    assert [r["file_name"] for r in rows] == ["PS-MAIN-A-0012_s01-va-i1.png", "PS-MAIN-A-0013_s01-va-i2.png",
                                              "PS-MAIN-A-0014_s02-vb-i1.png", "PS-MAIN-A-0015_s02-vb-i2.png"]
    assert all(re.fullmatch(r"PS-MAIN-A-\d{4}_[a-z0-9-]+\.png", r["file_name"]) for r in rows)
    r0 = rows[0]
    assert r0["manifest_id"] == "PS-MAIN-M-0001" and r0["run_id"].startswith("PS-MAIN-M-0001-")
    assert r0["model"] == "gemini-3.1-flash-image" and r0["model_version"] == "gemini-3.1-flash-image-001"
    assert (r0["width"], r0["height"], r0["mime"]) == ("64", "36", "image/png")
    assert r0["seed"] == "42" and rows[2]["seed"] == "n/a"
    assert r0["post_processing"] == "none" and r0["drive_file_id"] == "drive-file-1"
    assert r0["cost_estimate_usd"] == "0.151" and r0["image_size_requested"] == "4K"
    assert counter(repo) == 15
    sm = summary(repo)
    assert "**COMPLETE**" in sm and "| 4 | 4 | 0 | 4 | 0 | 0 | 0 | 0.604 | 5.00 |" in sm
    # the uploaded bytes are exactly the returned bytes (no re-encode)
    puts = [kw["data"] for m_, u, kw in s.calls if m_ == "put"]
    import hashlib
    assert [hashlib.sha256(b).hexdigest() for b in puts] == [r["sha256"] for r in rows]
    # drive folder plan: 01-generated/<run-id>
    folder_post = [kw for m_, u, kw in s.calls if m_ == "post" and u.endswith("/drive/v3/files")][0]
    assert folder_post["json"]["parents"] == ["gen-0"] and folder_post["json"]["name"] == r0["run_id"]
    assert_no_secrets(out, prov.read_text(), sm)


# ---------------------------------------------------------------- refusals (AC2)
@pytest.mark.parametrize("approvals", ["…", "pending ORCH review", "NOT APPROVED", "UNAPPROVED", "DRAFT"])
def test_refuses_unapproved(repo, capsys, approvals):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, approvals=approvals)
    s = FakeSession()
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_REFUSED and "[FAIL] approvals" in out
    assert s.calls == [] and counter(repo) == 11


def test_refuses_expired_approval(repo, capsys):
    import datetime as dt
    old = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=73)).strftime("%Y-%m-%dT%H:%MZ")
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, approvals=f"APPROVED ORCH-PS-MAIN {old}")
    s = FakeSession()
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_REFUSED and "[FAIL] approval not expired" in out and s.calls == []


def test_fresh_dated_approval_passes_and_undated_warns(repo, capsys):
    import datetime as dt
    fresh = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=1)).strftime("%Y-%m-%dT%H:%MZ")
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, approvals=f"APPROVED ORCH-PS-MAIN {fresh}")
    code, out = run(repo, m, FakeSession(), capsys, extra_args=("--dry-run",))
    assert code == pg.EXIT_OK and "[PASS] approval not expired" in out
    m = write_manifest(repo, approvals="APPROVED ORCH-PS-MAIN")
    code, out = run(repo, m, FakeSession(), capsys, extra_args=("--dry-run",))
    assert code == pg.EXIT_OK and "72 h expiry not checked" in out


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
    rows = [ROWS_2x2[0][:4] + ["guidance=7"] + ROWS_2x2[0][5:]]
    write_batch(repo, rows)
    m = write_manifest(repo)
    code, out = run(repo, m, FakeSession(), capsys)
    assert code == pg.EXIT_REFUSED and "unsupported parameter 'guidance'" in out


def test_refuses_missing_env_secret(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    env = dict(SECRETS)
    del env["GDRIVE_REFRESH_TOKEN"]
    s = FakeSession()
    code = pg.main([m], session=s, env=env, repo_root=repo, sleep=lambda x: None)
    out = capsys.readouterr().out
    assert code == pg.EXIT_REFUSED and "GDRIVE_REFRESH_TOKEN" in out and s.calls == []
    assert_no_secrets(out)


# ---------------------------------------------------------------- budget guard
def test_cost_cap_refuses_before_any_call_when_estimate_exceeds_cap(repo, capsys):
    write_batch(repo, ROWS_2x2)  # 4 × 0.151 = 0.604
    m = write_manifest(repo, extra="cost cap USD 0.50; min MP 0.001; imageSize 4K")
    s = FakeSession()
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_REFUSED and "[FAIL] estimate within cost cap" in out and s.calls == []


def test_cost_cap_stops_mid_run_before_exceeding(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, extra="cost cap USD 0.604; min MP 0.001; imageSize 4K")  # exactly the estimate
    s = FakeSession(gemini=[noimage_resp()])  # a billed response without an image forces one retry
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_STOPPED and "cost cap" in out
    assert s.n_gemini() == 4  # the 5th call would exceed the cap and is never made
    rows, _ = prov_rows(repo)
    assert len(rows) == 3
    sm = summary(repo)
    assert "**STOPPED**" in sm and "cost cap" in sm and "| 4 | 3 | 1 | 4 |" in sm


# ---------------------------------------------------------------- error / block / size guards
def test_three_consecutive_errors_stop(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession(gemini=[Resp(500, text="internal"), Resp(503, text="unavailable"), Resp(500, text="internal")])
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_STOPPED and "3 consecutive API errors" in out
    assert s.n_gemini() == 3 and counter(repo) == 11
    rows, _ = prov_rows(repo)
    assert rows == []
    assert "| 4 | 0 | 4 | 3 | 0 | 3 | 0 | 0.000 |" in summary(repo)


def test_errors_reset_after_success(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession(gemini=[Resp(500), Resp(500), image_resp(), Resp(500), Resp(500), image_resp()])
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_OK and s.n_gemini() == 8


def test_block_rate_stop(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession(gemini=[image_resp(), image_resp(), image_resp(), blocked_resp()])  # 1/4 = 25 % > 20 %
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_STOPPED and "safety block rate" in out
    assert len(prov_rows(repo)[0]) == 3


def test_block_below_rate_leaves_gap(repo, capsys):
    rows = [["S01", "a", "p", "", "", "1:1", "5", "no"]]
    write_batch(repo, rows)
    m = write_manifest(repo)
    s = FakeSession(gemini=[image_resp()] * 4 + [blocked_resp()])  # 1/5 = 20 %, not above
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_GAPS
    assert "COMPLETE-WITH-GAPS" in summary(repo) and "| S01 | a | 5 | 4 | 1 |" in summary(repo)


def test_undersize_stop_on_first_images(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo, extra="cost cap USD 5; imageSize 4K")  # default min MP 4.0
    s = FakeSession(gemini=[image_resp(1024, 576)])
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_STOPPED and "under-size" in out
    rows, _ = prov_rows(repo)
    assert len(rows) == 1 and rows[0]["mp"] == "0.59" and "below min MP" in rows[0]["notes"]
    assert s.n_gemini() == 1


def test_large_enough_image_passes_default_min_mp(repo, capsys):
    write_batch(repo, [["S01", "a", "p", "", "", "1:1", "1", "no"]])
    m = write_manifest(repo, extra="cost cap USD 5; imageSize 4K")
    code, _ = run(repo, m, FakeSession(gemini=[image_resp(2048, 2048)]), capsys)
    assert code == pg.EXIT_OK


def test_drive_upload_failure_halts_and_keeps_row(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession(upload_fail=True)
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_UNEXPECTED and "HALTED" in out
    rows, _ = prov_rows(repo)
    assert len(rows) == 1 and rows[0]["drive_file_id"] == "UPLOAD-FAILED" and counter(repo) == 12


def test_two_generated_folders_halt_before_spending(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    s = FakeSession(gen_folders=2)
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_UNEXPECTED and s.n_gemini() == 0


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
    rows, _ = prov_rows(repo)
    assert rows[0]["prompt_sent"] == sent and rows[0]["negative_prompt_sent"] == "Avoid: text, logos, watermark."
    assert rows[2]["prompt_sent"] == "Vertical farm interior under LED light. Avoid: people."
    # every call for one row uses the identical prompt (never altered mid-run)
    assert s.gemini_bodies[0] == s.gemini_bodies[1]


# ---------------------------------------------------------------- secrets
def test_redactor_patterns():
    r = pg.Redactor()
    r.add(SECRETS["GEMINI_API_KEY"])
    key_like = "AIza" + "B" * 35
    msg = (f"GET https://x/models/m:generateContent?key={key_like}&alt=json x-goog-api-key: "
           f"{SECRETS['GEMINI_API_KEY']} Authorization: Bearer abc.def {{\"refresh_token\": \"zzz\"}}")
    out = r(msg)
    assert key_like not in out and SECRETS["GEMINI_API_KEY"] not in out and "abc.def" not in out and "zzz" not in out
    assert out.count("[REDACTED]") >= 4


def test_secret_redaction_in_logs_and_files(repo, capsys):
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    leak = (f"bad key {SECRETS['GEMINI_API_KEY']} at https://generativelanguage.googleapis.com/x?key="
            f"{SECRETS['GEMINI_API_KEY']} token {ACCESS_TOKEN}")
    s = FakeSession(gemini=[Resp(400, text=leak), ConnectionError("conn to ?key=" + SECRETS["GEMINI_API_KEY"]),
                            Resp(401, text=leak)])
    code, out = run(repo, m, s, capsys)
    assert code == pg.EXIT_STOPPED
    assert "[REDACTED]" in out
    _, prov = prov_rows(repo)
    assert_no_secrets(out, summary(repo), prov.read_text())
    # the key went only into the request header, never into a URL
    for m_, u, kw in s.calls:
        assert SECRETS["GEMINI_API_KEY"] not in u


# ---------------------------------------------------------------- counter
def test_counter_never_reuses_numbers(repo, capsys):
    c = pg.AssetCounter(repo / "tools/state/ps-main-asset-counter.txt", "PS-MAIN", [repo / "registers"])
    assert c.peek(2) == ["PS-MAIN-A-0012", "PS-MAIN-A-0013"]
    assert counter(repo) == 11  # peek (dry run) does not consume
    a, b = c.allocate(), c.allocate()
    assert (a, b) == ("PS-MAIN-A-0012", "PS-MAIN-A-0013") and counter(repo) == 13
    # a number already used elsewhere in the repo is skipped even if the counter lags behind
    (repo / "registers/REGISTRY.md").write_text("| PS-MAIN-A-0020 | doc |\n")
    c2 = pg.AssetCounter(repo / "tools/state/ps-main-asset-counter.txt", "PS-MAIN", [repo / "registers"])
    assert c2.allocate() == "PS-MAIN-A-0021"
    # two consecutive runs never overlap
    write_batch(repo, ROWS_2x2)
    m = write_manifest(repo)
    run(repo, m, FakeSession(), capsys)
    first = [r["asset_id"] for r in prov_rows(repo)[0]]
    for p in (repo / "projects/PS-MAIN/runs").glob("*"):
        p.rename(p.with_name("old-" + p.name))
    m2 = write_manifest(repo, mid="PS-MAIN-M-0002")
    run(repo, m2, FakeSession(), capsys)
    files = [p for p in (repo / "projects/PS-MAIN/runs").glob("PS-MAIN-M-0002*provenance__r1.csv")]
    second = [r["asset_id"] for r in csv.DictReader(files[0].open(encoding="utf-8"))]
    assert first == ["PS-MAIN-A-0022", "PS-MAIN-A-0023", "PS-MAIN-A-0024", "PS-MAIN-A-0025"]
    assert second == ["PS-MAIN-A-0026", "PS-MAIN-A-0027", "PS-MAIN-A-0028", "PS-MAIN-A-0029"]
    assert counter(repo) == 29


def test_failed_attempts_do_not_consume_numbers(repo, capsys):
    write_batch(repo, [["S01", "a", "p", "", "", "1:1", "1", "no"]])
    m = write_manifest(repo)
    run(repo, m, FakeSession(gemini=[Resp(500), image_resp()]), capsys)
    assert [r["asset_id"] for r in prov_rows(repo)[0]] == ["PS-MAIN-A-0012"] and counter(repo) == 12


# ---------------------------------------------------------------- dry run, checksum parity (AC3)
def test_dry_run_on_samples_makes_no_calls(capsys):
    s = FakeSession()
    before = (REPO / "tools/state/ps-main-asset-counter.txt").read_text()
    code = pg.main(["--dry-run", "tools/samples/PS-MAIN-M-0000__sample-generation-manifest__r1.md"],
                   session=s, env={}, repo_root=REPO)
    out = capsys.readouterr().out
    assert code == pg.EXIT_OK, out
    assert s.calls == []
    for needle in ["rows: 3", "images planned: 5", "estimated cost USD 0.755", "drive path: media folder",
                   "/ 01-generated / PS-MAIN-M-0000-", "_s01-va-i1.<ext>", "_s03-vb-i1.<ext>", "all checks PASS"]:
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


# ---------------------------------------------------------------- workflow (AC5)
def test_workflow_yaml():
    wf = yaml.safe_load((REPO / ".github/workflows/ps-generate.yml").read_text())
    on = wf.get("on", wf.get(True))
    assert list(on) == ["workflow_dispatch"]
    assert on["workflow_dispatch"]["inputs"]["manifest"]["required"] is True
    assert wf["permissions"] == {"contents": "write"}
    assert wf["concurrency"]["group"] and wf["concurrency"]["cancel-in-progress"] is False
    raw = (REPO / ".github/workflows/ps-generate.yml").read_text()
    assert set(re.findall(r"secrets\.([A-Z_]+)", raw)) == {
        "GEMINI_API_KEY", "GDRIVE_CLIENT_ID", "GDRIVE_CLIENT_SECRET", "GDRIVE_REFRESH_TOKEN"}
    steps = wf["jobs"]["generate"]["steps"]
    runs = [st.get("run", "") for st in steps]
    i_pre = next(i for i, r in enumerate(runs) if "ps_generate.py --dry-run" in r)
    i_gen = next(i for i, st in enumerate(steps) if st.get("id") == "gen")
    assert i_pre < i_gen  # preflight (approval, checksum, risk) must pass before generation
    assert "if" not in steps[i_gen]  # generation runs only after every earlier step succeeded
    assert "${{ inputs.manifest }}" not in "".join(runs)  # no expression injection into scripts


# ---------------------------------------------------------------- OAuth helper
def test_oauth_consent_url():
    url = oauth.consent_url("cid-1")
    for part in ["client_id=cid-1", "redirect_uri=http%3A%2F%2Flocalhost", "access_type=offline", "prompt=consent",
                 "response_type=code", "scope=https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fdrive"]:
        assert part in url


def test_oauth_exchange_pipes_token_to_gh_without_printing(capsys):
    class S:
        def __init__(self):
            self.posts = []

        def post(self, url, **kw):
            self.posts.append(kw["data"])
            return Resp(200, {"refresh_token": SECRETS["GDRIVE_REFRESH_TOKEN"], "access_token": ACCESS_TOKEN})

        def get(self, url, **kw):
            assert kw["headers"]["Authorization"] == f"Bearer {ACCESS_TOKEN}"
            return Resp(200, {"files": [{"name": "02-curated"}, {"name": "01-generated"}]})

    calls = []

    def fake_run(cmd, input=None, text=None, capture_output=None):
        calls.append((cmd, input))
        return subprocess.CompletedProcess(cmd, 0, "", "")

    answers = iter(["http://localhost/?code=4%2Fcode-xyz&scope=drive", SECRETS["GDRIVE_CLIENT_SECRET"]])
    sess = S()
    code = oauth.main(["exchange", "--client-id", "cid-1", "--repo", "o/r", "--verify"], session=sess,
                      run=fake_run, ask=lambda prompt: next(answers), env={})
    out = capsys.readouterr().out
    assert code == 0
    assert calls == [(["gh", "secret", "set", "GDRIVE_REFRESH_TOKEN", "--repo", "o/r"], SECRETS["GDRIVE_REFRESH_TOKEN"])]
    assert sess.posts[0]["code"] == "4/code-xyz" and sess.posts[0]["redirect_uri"] == "http://localhost"
    assert "01-generated" in out
    assert_no_secrets(out)


def test_oauth_exchange_without_refresh_token_fails():
    class S:
        def post(self, url, **kw):
            return Resp(200, {"access_token": ACCESS_TOKEN})

    with pytest.raises(SystemExit) as e:
        oauth.exchange(S(), "https://t", "cid", "sec", "code")
    assert "no refresh token" in str(e.value) and ACCESS_TOKEN not in str(e.value)
