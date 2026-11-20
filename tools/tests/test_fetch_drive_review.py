"""Tests for tools/fetch_drive_review.py (PS-MAIN-T-0017).
All Drive HTTP is mocked; sockets are blocked by conftest.py (FND-16)."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
from pathlib import Path

import pytest
from PIL import Image

import fetch_drive_review as fdr
import ps_generate as pg

SECRETS = {
    "GDRIVE_CLIENT_ID": "cid-test-123.apps.example",
    "GDRIVE_CLIENT_SECRET": "csec-test-SECRET-abcdef",
    "GDRIVE_REFRESH_TOKEN": "rt-test-SECRET-refresh-xyz",
}
ACCESS_TOKEN = "at-test-SECRET-access-777"
GEN = "gen-folder-id"
RUN = "PS-MAIN-M-0001-run1-20261116T130618Z"
API = "https://www.googleapis.com/drive/v3"
TOKEN_URL = "https://oauth2.googleapis.com/token"


def jpeg(w: int, h: int, color=(10, 120, 200)) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (w, h), color).save(buf, "JPEG")
    return buf.getvalue()


def png(w: int, h: int) -> bytes:
    buf = io.BytesIO()
    Image.new("RGBA", (w, h), (200, 30, 30, 255)).save(buf, "PNG")
    return buf.getvalue()


class Resp:
    def __init__(self, status=200, payload=None, content=b"", text=None):
        self.status_code = status
        self._payload = payload
        self.content = content
        self.text = text if text is not None else (json.dumps(payload) if payload is not None else "")

    def json(self):
        if self._payload is None:
            raise ValueError("no json")
        return self._payload


class FakeDrive:
    """Drive v3 + OAuth token endpoint. folders: {run name: {file name: bytes}}."""

    def __init__(self, folders, token_resp=None, page_size=None, extra_files=None):
        self.folders = folders
        self.token_resp = token_resp
        self.page_size = page_size
        self.extra_files = extra_files or {}
        self.calls = []
        self.downloads = []
        self.ids = {}
        for run, files in folders.items():
            for name, data in files.items():
                self.ids[f"f-{run}-{name}"] = data

    def _rec(self, method, url, kw):
        self.calls.append((method, url, kw))

    def post(self, url, **kw):
        self._rec("post", url, kw)
        if url == TOKEN_URL:
            return self.token_resp or Resp(200, {"access_token": ACCESS_TOKEN, "expires_in": 3599})
        raise AssertionError(f"unexpected POST {url}")

    def get(self, url, **kw):
        self._rec("get", url, kw)
        assert kw["headers"]["Authorization"] == f"Bearer {ACCESS_TOKEN}"
        params = kw.get("params") or {}
        if url == API + "/files":
            q = params["q"]
            if q.startswith(f"'{GEN}' in parents"):
                name = q.split("name = '", 1)[1].split("'", 1)[0]
                hits = [{"id": f"folder-{name}", "name": name, "mimeType": fdr.FOLDER_MIME}] if name in self.folders else []
                return Resp(200, {"files": hits})
            fid = q.split("'", 2)[1]
            run = fid.removeprefix("folder-")
            files = [{"id": f"f-{run}-{n}", "name": n, "mimeType": "image/jpeg" if n.endswith(".jpg") else "image/png",
                      "size": str(len(d)), "md5Checksum": hashlib.md5(d).hexdigest()}
                     for n, d in self.folders[run].items()]
            files += self.extra_files.get(run, [])
            if self.page_size:
                start = int(params.get("pageToken") or 0)
                chunk = files[start:start + self.page_size]
                nxt = start + self.page_size
                body = {"files": chunk}
                if nxt < len(files):
                    body["nextPageToken"] = str(nxt)
                return Resp(200, body)
            return Resp(200, {"files": files})
        if url.startswith(API + "/files/") and params.get("alt") == "media":
            fid = url.rsplit("/", 1)[1]
            self.downloads.append(fid)
            return Resp(200, content=self.ids[fid])
        raise AssertionError(f"unexpected GET {url}")


@pytest.fixture
def repo(tmp_path):
    (tmp_path / "projects/PS-MAIN/runs").mkdir(parents=True)
    (tmp_path / "tools/state").mkdir(parents=True)
    return tmp_path


def write_queue(repo: Path, text: str) -> None:
    (repo / "tools/state/codex-review-queue.txt").write_text(text, encoding="utf-8")


def write_prov(repo: Path, rows: list[dict]) -> None:
    p = repo / "projects/PS-MAIN/runs/PS-MAIN-M-0001__run-1-test-provenance__r1.csv"
    with p.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=pg.PROVENANCE_COLUMNS)
        w.writeheader()
        for r in rows:
            w.writerow({**{c: "" for c in pg.PROVENANCE_COLUMNS}, **r})


def prow(name: str, data: bytes, run: str = RUN, drive_id: str = "x") -> dict:
    return {"asset_id": name.split("_")[0], "file_name": name, "run_id": run,
            "sha256": hashlib.sha256(data).hexdigest(), "drive_file_id": drive_id}


def config():
    cfg = pg.load_config()
    cfg["drive"]["generated_folder_id"] = GEN
    return cfg


def run(repo, session, env=None, argv=()):
    return fdr.main(list(argv), session=session, env=SECRETS if env is None else env,
                    repo_root=repo, config=config(), sleep=lambda s: None)


def assert_no_secrets(*texts):
    for t in texts:
        for v in list(SECRETS.values()) + [ACCESS_TOKEN]:
            assert v not in t


IMG_A = jpeg(4000, 3000)
IMG_B = png(1200, 2400)
NAME_A = "PS-MAIN-A-1006_mom-s01-vv1-i1.jpg"
NAME_B = "PS-MAIN-A-1007_mom-s05-vv1-i1.png"


# ---------------------------------------------------------------- queue parsing
def test_queue_parsing_comments_blanks_duplicates():
    text = "# header\n\nRUN-A\n  RUN-B   # trailing comment\nRUN-A\n#RUN-C\n"
    assert fdr.parse_queue(text) == ["RUN-A", "RUN-B"]


@pytest.mark.parametrize("bad", ["../etc", "a/b", "x' or name contains '", ".hidden", "a b"])
def test_queue_rejects_unsafe_names(bad):
    with pytest.raises(fdr.Refused):
        fdr.parse_queue(bad + "\n")


def test_real_queue_file_parses():
    names = fdr.parse_queue((Path(fdr.REPO_ROOT) / fdr.DEFAULT_QUEUE).read_text(encoding="utf-8"))
    assert RUN in names


def test_empty_queue_exits_zero_without_secrets_or_network(repo, capsys):
    write_queue(repo, "# nothing queued\n")
    s = FakeDrive({})
    assert run(repo, s, env={}) == 0
    assert s.calls == []
    assert "nothing to fetch" in capsys.readouterr().out


def test_missing_queue_file_refused(repo, capsys):
    s = FakeDrive({})
    assert run(repo, s) == fdr.EXIT_REFUSED
    assert "queue file not found" in capsys.readouterr().out
    assert s.calls == []


# ---------------------------------------------------------------- happy path
def test_happy_path_downloads_verifies_and_crops(repo, capsys):
    write_queue(repo, f"# queue\n{RUN}\n")
    write_prov(repo, [prow(NAME_A, IMG_A), prow(NAME_B, IMG_B)])
    s = FakeDrive({RUN: {NAME_A: IMG_A, NAME_B: IMG_B}})
    assert run(repo, s) == 0
    out = capsys.readouterr().out
    dest = repo / "_review" / RUN
    assert (dest / NAME_A).read_bytes() == IMG_A
    assert (dest / NAME_B).read_bytes() == IMG_B
    for stem, (w, h) in ((Path(NAME_A).stem, (4000, 3000)), (Path(NAME_B).stem, (1200, 2400))):
        with Image.open(dest / "crops" / f"{stem}__view.jpg") as v:
            assert max(v.size) == min(1600, max(w, h))
            assert v.format == "JPEG"
        for i in range(1, 5):
            with Image.open(dest / "crops" / f"{stem}__q{i}.jpg") as q:
                assert max(q.size) <= 1600
    with Image.open(dest / "crops" / f"{Path(NAME_A).stem}__q1.jpg") as q:
        assert q.size == (2000 * 1600 // 2000, 1500 * 1600 // 2000)
    assert "folders: 1   files: 2   downloaded: 2" in out
    assert f"bytes: {len(IMG_A) + len(IMG_B)}" in out
    assert "mismatches: 0" in out
    assert out.strip().endswith("OK")
    assert not list(dest.glob("*.part")) and not list((dest / "crops").glob("*.part"))


def test_paginated_listing_and_non_images_ignored(repo, capsys):
    write_queue(repo, RUN + "\n")
    files = {f"PS-MAIN-A-{1000 + i}_x.jpg": jpeg(40, 30) for i in range(5)}
    write_prov(repo, [prow(n, d) for n, d in files.items()])
    s = FakeDrive({RUN: files}, page_size=2,
                  extra_files={RUN: [{"id": "txt", "name": "notes.txt", "mimeType": "text/plain"},
                                     {"id": "sub", "name": "sub", "mimeType": fdr.FOLDER_MIME}]})
    assert run(repo, s) == 0
    assert sorted(p.name for p in (repo / "_review" / RUN).glob("*.jpg")) == sorted(files)
    assert "txt" not in s.downloads and "sub" not in s.downloads


def test_file_without_provenance_row_is_reported_not_failed(repo, capsys):
    write_queue(repo, RUN + "\n")
    write_prov(repo, [prow(NAME_A, IMG_A)])
    s = FakeDrive({RUN: {NAME_A: IMG_A, NAME_B: IMG_B}})
    assert run(repo, s) == 0
    out = capsys.readouterr().out
    assert "files without a provenance row" in out and f"{RUN}/{NAME_B}" in out


def test_provenance_row_missing_on_drive_is_reported(repo, capsys):
    write_queue(repo, RUN + "\n")
    write_prov(repo, [prow(NAME_A, IMG_A), prow("PS-MAIN-A-1099_gone.jpg", b"zz"),
                      prow("PS-MAIN-A-1098_failed.jpg", b"yy", drive_id="")])
    s = FakeDrive({RUN: {NAME_A: IMG_A}})
    assert run(repo, s) == 0
    out = capsys.readouterr().out
    assert "PS-MAIN-A-1099_gone.jpg" in out
    assert "PS-MAIN-A-1098_failed.jpg" not in out  # upload never happened: no drive_file_id


# ---------------------------------------------------------------- failures
def test_missing_folder_exits_3(repo, capsys):
    write_queue(repo, f"{RUN}\nPS-MAIN-M-0009-run1-20990101T000000Z\n")
    write_prov(repo, [prow(NAME_A, IMG_A)])
    s = FakeDrive({RUN: {NAME_A: IMG_A}})
    assert run(repo, s) == fdr.EXIT_MISSING
    out = capsys.readouterr().out
    assert "run folder 'PS-MAIN-M-0009-run1-20990101T000000Z' not found" in out
    assert (repo / "_review" / RUN / NAME_A).is_file()  # other folders still fetched
    assert "missing folders: PS-MAIN-M-0009-run1-20990101T000000Z" in out


def test_hash_mismatch_exits_4_and_does_not_save(repo, capsys):
    write_queue(repo, RUN + "\n")
    write_prov(repo, [prow(NAME_A, b"something else"), prow(NAME_B, IMG_B)])
    s = FakeDrive({RUN: {NAME_A: IMG_A, NAME_B: IMG_B}})
    assert run(repo, s) == fdr.EXIT_FAILED
    out = capsys.readouterr().out
    dest = repo / "_review" / RUN
    assert not (dest / NAME_A).exists()
    assert not (dest / "crops" / f"{Path(NAME_A).stem}__view.jpg").exists()
    assert (dest / NAME_B).is_file()
    assert "mismatches: 1" in out and "HASH MISMATCH" in out and "hash mismatch" in out


def test_missing_secrets_refused_before_any_call(repo, capsys):
    write_queue(repo, RUN + "\n")
    s = FakeDrive({RUN: {}})
    env = {k: v for k, v in SECRETS.items() if k != "GDRIVE_REFRESH_TOKEN"}
    assert run(repo, s, env=env) == fdr.EXIT_REFUSED
    out = capsys.readouterr().out
    assert "GDRIVE_REFRESH_TOKEN not set" in out
    assert s.calls == []
    assert_no_secrets(out)


def test_secret_redaction_on_token_error(repo, capsys):
    write_queue(repo, RUN + "\n")
    echo = Resp(400, text=f"invalid_grant for refresh_token={SECRETS['GDRIVE_REFRESH_TOKEN']} "
                          f"client_secret {SECRETS['GDRIVE_CLIENT_SECRET']} id {SECRETS['GDRIVE_CLIENT_ID']}")
    s = FakeDrive({RUN: {NAME_A: IMG_A}}, token_resp=echo)
    assert run(repo, s) == fdr.EXIT_FAILED
    out = capsys.readouterr().out
    assert "token refresh failed" in out and "[REDACTED]" in out
    assert_no_secrets(out)


def test_secret_redaction_of_access_token_in_errors(repo, capsys):
    write_queue(repo, RUN + "\n")

    class Leaky(FakeDrive):
        def get(self, url, **kw):
            self._rec("get", url, kw)
            raise ConnectionError(f"boom with header {kw['headers']['Authorization']}")

    s = Leaky({RUN: {}})
    assert run(repo, s) == fdr.EXIT_FAILED
    out = capsys.readouterr().out
    assert_no_secrets(out)
    assert "ConnectionError" in out


# ---------------------------------------------------------------- idempotency
def test_idempotent_second_run_skips_downloads(repo, capsys):
    write_queue(repo, RUN + "\n")
    write_prov(repo, [prow(NAME_A, IMG_A)])
    s1 = FakeDrive({RUN: {NAME_A: IMG_A, NAME_B: IMG_B}})  # B has no row: md5 path
    assert run(repo, s1) == 0
    view = repo / "_review" / RUN / "crops" / f"{Path(NAME_A).stem}__view.jpg"
    mtime = view.stat().st_mtime_ns
    capsys.readouterr()
    s2 = FakeDrive({RUN: {NAME_A: IMG_A, NAME_B: IMG_B}})
    assert run(repo, s2) == 0
    out = capsys.readouterr().out
    assert s2.downloads == []
    assert "downloaded: 0   skipped: 2" in out and "bytes: 0" in out and "crops written: 0" in out
    assert view.stat().st_mtime_ns == mtime


def test_corrupt_local_copy_is_redownloaded(repo, capsys):
    write_queue(repo, RUN + "\n")
    write_prov(repo, [prow(NAME_A, IMG_A)])
    dest = repo / "_review" / RUN
    dest.mkdir(parents=True)
    (dest / NAME_A).write_bytes(b"truncated")
    s = FakeDrive({RUN: {NAME_A: IMG_A}})
    assert run(repo, s) == 0
    assert (dest / NAME_A).read_bytes() == IMG_A
    assert len(s.downloads) == 1


# ---------------------------------------------------------------- read-only guarantee
def test_only_reads_drive(repo, capsys):
    write_queue(repo, RUN + "\n")
    write_prov(repo, [prow(NAME_A, IMG_A)])
    s = FakeDrive({RUN: {NAME_A: IMG_A}})
    assert run(repo, s) == 0
    for method, url, _ in s.calls:
        assert (method, url) == ("post", TOKEN_URL) or (method == "get" and url.startswith(API + "/files"))
    assert all("upload" not in url for _, url, _ in s.calls)


@pytest.mark.parametrize("method,url", [
    ("post", API + "/files"), ("patch", API + "/files/abc"), ("delete", API + "/files/abc"),
    ("put", API + "/files/abc"), ("post", "https://www.googleapis.com/upload/drive/v3/files"),
    ("get", "https://example.com/files"),
])
def test_guard_refuses_writes(method, url):
    class Boom:
        def __getattr__(self, name):
            raise AssertionError("request must not be sent")

    d = fdr.ReadOnlyDrive(Boom(), config(), "a", "b", "c", pg.Redactor(), sleep=lambda s: None)
    with pytest.raises(fdr.ReadOnlyViolation):
        d._call(method, url, "test")


def test_source_has_no_write_calls():
    src = (Path(fdr.__file__)).read_text(encoding="utf-8")
    for needle in ('"patch"', '"delete"', '"put"', "upload_base", "uploadType"):
        assert needle not in src
    assert src.count('"post"') == 2  # guard allow-rule + token refresh only


def test_unsafe_drive_file_name_refused(repo, capsys):
    write_queue(repo, RUN + "\n")
    s = FakeDrive({RUN: {}}, extra_files={RUN: [{"id": "evil", "name": "../../evil.jpg", "mimeType": "image/jpeg"}]})
    assert run(repo, s) == fdr.EXIT_FAILED
    assert "unsafe file name" in capsys.readouterr().out
    assert not (repo / "evil.jpg").exists()


def test_codex_setup_script_and_gitignore():
    root = Path(fdr.REPO_ROOT)
    sh = (root / "tools/codex-setup.sh").read_text(encoding="utf-8")
    assert "pip install -r tools/requirements-generate.txt" in sh
    assert 'python3 -m pip install -r tools/requirements-generate.txt || echo "WARNING: pip install failed"' in sh
    assert 'cd "$(dirname "$0")/.."' in sh
    assert "bash tools/codex-setup.sh" in sh
    assert "python3 tools/fetch_drive_review.py ||" in sh  # soft-fail (orchestrator change, DR-0081)
    assert "_review/" in (root / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert "## Image audits (A2)" in (root / "AGENTS.md").read_text(encoding="utf-8")


# ---------------------------------------------------------------- r2 (A1 findings)
def test_fnd1_secret_straddling_truncation_is_redacted(repo, capsys):
    write_queue(repo, RUN + "\n")
    secret = SECRETS["GDRIVE_CLIENT_SECRET"]
    for pad in range(fdr.ERR_MAX - 20, fdr.ERR_MAX + 2):  # secret starts just before the cut
        text = "x" * (pad - len("HTTP 400: ")) + secret + " tail"
        s = FakeDrive({RUN: {}}, token_resp=Resp(400, text=text))
        assert run(repo, s) == fdr.EXIT_FAILED
        out = capsys.readouterr().out
        status = (repo / "_review" / fdr.STATUS_FILE).read_text(encoding="utf-8")
        for t in (out, status):
            assert secret[:6] not in t
            assert_no_secrets(t)


@pytest.mark.parametrize("key,value", [("token_url", "https://evil.example/token"),
                                       ("api_base", "https://evil.example/drive/v3")])
def test_fnd3_endpoints_pinned(repo, capsys, key, value):
    write_queue(repo, RUN + "\n")
    cfg = config()
    cfg["drive"][key] = value
    s = FakeDrive({RUN: {NAME_A: IMG_A}})
    assert fdr.main([], session=s, env=SECRETS, repo_root=repo, config=cfg, sleep=lambda x: None) == fdr.EXIT_REFUSED
    assert "pinned" in capsys.readouterr().out
    assert s.calls == []


def test_fnd3_client_uses_pinned_urls():
    d = fdr.ReadOnlyDrive(object(), config(), "a", "b", "c", pg.Redactor())
    assert d.token_url == "https://oauth2.googleapis.com/token"
    assert d.api == "https://www.googleapis.com/drive/v3"


def test_fnd2_mismatch_moves_earlier_copy_and_crops_to_rejected(repo, capsys):
    write_queue(repo, RUN + "\n")
    write_prov(repo, [prow(NAME_A, IMG_A)])
    assert run(repo, FakeDrive({RUN: {NAME_A: IMG_A}})) == 0
    dest = repo / "_review" / RUN
    stem = Path(NAME_A).stem
    (dest / NAME_A).write_bytes(b"tampered")  # local copy now wrong, Drive copy also wrong
    capsys.readouterr()
    other = jpeg(50, 50, (1, 2, 3))
    assert run(repo, FakeDrive({RUN: {NAME_A: other}})) == fdr.EXIT_FAILED
    assert not (dest / NAME_A).exists()
    assert not list((dest / "crops").glob(f"{stem}__*"))
    assert (dest / "_rejected" / NAME_A).read_bytes() == b"tampered"
    assert sorted(p.name for p in (dest / "_rejected" / "crops").iterdir()) == sorted(
        t.name for t in fdr.crop_targets(dest / "crops", stem))
    status = (repo / "_review" / fdr.STATUS_FILE).read_text(encoding="utf-8")
    assert "files_rejected (hash mismatch, not saved): 1" in status
    assert f"{RUN}/_rejected/{NAME_A}" in status


def test_fnd4_status_file_on_success(repo, capsys):
    write_queue(repo, RUN + "\n")
    write_prov(repo, [prow(NAME_A, IMG_A), prow("PS-MAIN-A-1099_gone.jpg", b"zz")])
    assert run(repo, FakeDrive({RUN: {NAME_A: IMG_A, NAME_B: IMG_B}})) == 0
    st = (repo / "_review" / fdr.STATUS_FILE).read_text(encoding="utf-8")
    assert "outcome: OK   exit_code: 0" in st
    assert re.search(r"started_utc: \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", st)
    assert "finished_utc: " in st
    assert f"folders_fetched: 1\n  {RUN}" in st
    assert "files_verified (downloaded this run): 2" in st
    assert "files_without_provenance_row: 1" in st
    assert "files_missing (provenance row with drive_file_id, not on Drive): 1" in st
    capsys.readouterr()
    assert run(repo, FakeDrive({RUN: {NAME_A: IMG_A, NAME_B: IMG_B}})) == 0
    st = (repo / "_review" / fdr.STATUS_FILE).read_text(encoding="utf-8")
    assert "files_skipped (already present, hash ok): 2" in st


@pytest.mark.parametrize("case", ["refused", "missing", "failed"])
def test_fnd4_status_file_on_failures(repo, capsys, case):
    write_queue(repo, ("PS-MAIN-M-0009-run1-20990101T000000Z" if case == "missing" else RUN) + "\n")
    env = {} if case == "refused" else SECRETS
    tok = Resp(400, text="bad") if case == "failed" else None
    code = run(repo, FakeDrive({RUN: {}}, token_resp=tok), env=env)
    st = (repo / "_review" / fdr.STATUS_FILE).read_text(encoding="utf-8")
    exp = {"refused": (fdr.EXIT_REFUSED, "REFUSED"), "missing": (fdr.EXIT_MISSING, "FAILED"),
           "failed": (fdr.EXIT_FAILED, "FAILED")}[case]
    assert code == exp[0]
    assert f"outcome: {exp[1]}   exit_code: {exp[0]}" in st
    assert_no_secrets(st, capsys.readouterr().out)


def test_fnd9_exif_orientation_applied(repo, tmp_path):
    im = Image.new("RGB", (400, 200), (0, 0, 0))
    exif = Image.Exif()
    exif[0x0112] = 6  # rotate 90 CW on display
    src = tmp_path / "PS-MAIN-A-2000_rot.jpg"
    im.save(src, "JPEG", exif=exif)
    fdr.make_crops(src, tmp_path / "crops")
    with Image.open(tmp_path / "crops" / "PS-MAIN-A-2000_rot__view.jpg") as v:
        assert v.size == (200, 400)


def test_fnd9_alpha_composited_on_white(tmp_path):
    src = tmp_path / "PS-MAIN-A-2001_alpha.png"
    Image.new("RGBA", (100, 100), (255, 0, 0, 0)).save(src, "PNG")  # fully transparent red
    fdr.make_crops(src, tmp_path / "crops")
    with Image.open(tmp_path / "crops" / "PS-MAIN-A-2001_alpha__view.jpg") as v:
        r, g, b = v.convert("RGB").getpixel((50, 50))
        assert min(r, g, b) > 245


def test_fnd9_duplicate_stems_refused(repo, capsys):
    write_queue(repo, RUN + "\n")
    s = FakeDrive({RUN: {"PS-MAIN-A-3000_x.jpg": jpeg(20, 20), "PS-MAIN-A-3000_x.png": png(20, 20)}})
    assert run(repo, s) == fdr.EXIT_FAILED
    assert "share the stem" in capsys.readouterr().out
    assert s.downloads == []


def test_fnd11_401_refreshes_once_and_retries(repo, capsys):
    write_queue(repo, RUN + "\n")
    write_prov(repo, [prow(NAME_A, IMG_A)])

    class Expiring(FakeDrive):
        first = True

        def get(self, url, **kw):
            if self.first:
                self.first = False
                self._rec("get", url, kw)
                return Resp(401, text="expired")
            return super().get(url, **kw)

    s = Expiring({RUN: {NAME_A: IMG_A}})
    assert run(repo, s) == 0
    assert sum(1 for m, u, _ in s.calls if u == TOKEN_URL) == 2


def test_fnd11_5xx_backoff_then_success(repo, capsys):
    write_queue(repo, RUN + "\n")
    write_prov(repo, [prow(NAME_A, IMG_A)])
    sleeps = []

    class Flaky(FakeDrive):
        fails = 2

        def get(self, url, **kw):
            if self.fails:
                self.fails -= 1
                self._rec("get", url, kw)
                return Resp(503, text="backend")
            return super().get(url, **kw)

    s = Flaky({RUN: {NAME_A: IMG_A}})
    code = fdr.main([], session=s, env=SECRETS, repo_root=repo, config=config(), sleep=sleeps.append)
    assert code == 0 and sleeps == [2, 4]


def test_fnd11_5xx_exhausted_fails(repo, capsys):
    write_queue(repo, RUN + "\n")

    class Down(FakeDrive):
        def get(self, url, **kw):
            self._rec("get", url, kw)
            return Resp(503, text="backend")

    sleeps = []
    s = Down({RUN: {}})
    assert fdr.main([], session=s, env=SECRETS, repo_root=repo, config=config(), sleep=sleeps.append) == fdr.EXIT_FAILED
    assert sleeps == [2, 4]
    assert "HTTP 503" in capsys.readouterr().out


def test_fnd11_duplicate_folders_skip_that_folder_only(repo, capsys):
    other = "PS-MAIN-M-0002-run1-20261120T000000Z"
    write_queue(repo, f"{RUN}\n{other}\n")
    write_prov(repo, [prow(NAME_A, IMG_A, run=other)])

    class Dup(FakeDrive):
        def get(self, url, **kw):
            q = (kw.get("params") or {}).get("q", "")
            if q.startswith(f"'{GEN}' in parents") and f"name = '{RUN}'" in q:
                self._rec("get", url, kw)
                return Resp(200, {"files": [{"id": "d1", "name": RUN, "mimeType": fdr.FOLDER_MIME},
                                            {"id": "d2", "name": RUN, "mimeType": fdr.FOLDER_MIME}]})
            return super().get(url, **kw)

    s = Dup({RUN: {}, other: {NAME_A: IMG_A}})
    assert run(repo, s) == fdr.EXIT_FAILED
    out = capsys.readouterr().out
    assert "2 folders named" in out
    assert not (repo / "_review" / RUN).exists()
    assert (repo / "_review" / other / NAME_A).is_file()
