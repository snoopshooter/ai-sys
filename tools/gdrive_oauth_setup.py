#!/usr/bin/env python3
"""gdrive_oauth_setup.py — one-time OAuth consent for the PS-MAIN Drive uploads (DR-0055, DR-0060; PS-MAIN-T-0012 r2).

Alternative route. The primary route (DR-0060) is Google OAuth Playground with a Web client — see
tools/README-generate.md §1. This helper needs an OAuth client of type *Desktop app* (redirect http://localhost)
and `gh` logged in to the repository. Scope: https://www.googleapis.com/auth/drive.file (non-sensitive; the app
sees only files and folders it created).

  1. python3 tools/gdrive_oauth_setup.py url --client-id <Desktop client ID>
       prints the consent URL (installed-app flow, offline access). Open it, consent, and copy the full
       http://localhost/?code=… address from the browser bar (the page itself will not load — expected).
  2. python3 tools/gdrive_oauth_setup.py exchange --client-id <ID> --repo <owner/repo> [--verify]
       asks (hidden input) for the pasted redirect URL or code, and for the client secret unless
       GDRIVE_CLIENT_SECRET is set; exchanges them and pipes the refresh token straight into
       `gh secret set GDRIVE_REFRESH_TOKEN` via stdin. The token is never printed or written.
       --verify finds or creates the app-owned folder `01-generated` (in My Drive root) and prints its ID,
       so the orchestrator can move it under media (DR-0060) and optionally set drive.generated_folder_id.

Secrets: the client secret is never accepted as a command-line argument (shell history); tokens exist only
in memory, and every message (including gh's stderr) passes through the runner's Redactor (L5§6).
"""
from __future__ import annotations

import argparse
import getpass
import json
import os
import subprocess
import sys
import urllib.parse
from pathlib import Path
from typing import Callable

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ps_generate import Redactor  # noqa: E402

CONFIG = Path(__file__).resolve().parent / "config" / "ps-generate.json"
AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
REDIRECT = "http://localhost"
SECRET_NAME = "GDRIVE_REFRESH_TOKEN"
FOLDER = "application/vnd.google-apps.folder"


def _cfg() -> dict:
    return json.loads(CONFIG.read_text(encoding="utf-8"))["drive"]


def consent_url(client_id: str, redirect: str = REDIRECT, scope: str | None = None) -> str:
    q = {"client_id": client_id, "redirect_uri": redirect, "response_type": "code", "scope": scope or _cfg()["scope"],
         "access_type": "offline", "prompt": "consent"}
    return AUTH_URL + "?" + urllib.parse.urlencode(q)


def extract_code(pasted: str) -> str:
    pasted = pasted.strip()
    if pasted.startswith("http"):
        qs = urllib.parse.parse_qs(urllib.parse.urlparse(pasted).query)
        if "error" in qs:
            raise SystemExit(f"consent failed: {qs['error'][0]}")
        if "code" not in qs:
            raise SystemExit("no ?code= in the pasted URL")
        return qs["code"][0]
    if not pasted:
        raise SystemExit("nothing pasted")
    return pasted


def exchange(session, token_url: str, client_id: str, client_secret: str, code: str,
             redirect: str = REDIRECT) -> dict:
    resp = session.post(token_url, timeout=60, data={
        "code": code, "client_id": client_id, "client_secret": client_secret,
        "redirect_uri": redirect, "grant_type": "authorization_code"})
    if resp.status_code != 200:
        try:
            err = resp.json().get("error", "unknown")  # error code only; never echo the body
        except Exception:
            err = "unknown"
        raise SystemExit(f"token exchange failed: HTTP {resp.status_code} ({err})")
    tokens = resp.json()
    if not tokens.get("refresh_token"):
        raise SystemExit("no refresh token returned — revoke the app's access in your Google account and retry "
                         "(prompt=consent and access_type=offline are already set)")
    return tokens


def set_secret(token: str, repo: str | None, redact: Redactor, run: Callable = subprocess.run) -> None:
    cmd = ["gh", "secret", "set", SECRET_NAME]
    if repo:
        cmd += ["--repo", repo]
    res = run(cmd, input=token, text=True, capture_output=True)
    if res.returncode != 0:
        detail = redact((res.stderr or "").strip())[:500]
        raise SystemExit(f"`gh secret set` failed (exit {res.returncode}): {detail or 'no stderr'}")


def ensure_generated_folder(session, api_base: str, access_token: str, name: str) -> tuple[str, str]:
    """Find the single app-created folder `name` (drive.file sees only app-created items) or create it in root."""
    auth = {"Authorization": f"Bearer {access_token}"}
    resp = session.get(api_base + "/files", timeout=60, headers=auth,
                       params={"q": f"name = '{name}' and mimeType = '{FOLDER}' and trashed = false",
                               "fields": "files(id,name)", "spaces": "drive"})
    if resp.status_code != 200:
        raise SystemExit(f"verification failed: HTTP {resp.status_code}")
    files = resp.json().get("files", [])
    if len(files) > 1:
        raise SystemExit(f"{len(files)} app-created '{name}' folders exist — keep one, or set drive.generated_folder_id")
    if files:
        return files[0]["id"], "found"
    resp = session.post(api_base + "/files", timeout=60, headers=auth, params={"fields": "id"},
                        json={"name": name, "mimeType": FOLDER})
    if resp.status_code != 200:
        raise SystemExit(f"folder create failed: HTTP {resp.status_code}")
    return resp.json()["id"], "created in My Drive root"


def main(argv: list[str] | None = None, *, session=None, run: Callable = subprocess.run,
         ask: Callable = getpass.getpass, env: dict | None = None) -> int:
    cfg = _cfg()
    env = dict(os.environ) if env is None else env
    ap = argparse.ArgumentParser(description="One-time Google Drive OAuth setup for PS-MAIN (DR-0055, DR-0060)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    u = sub.add_parser("url", help="print the consent URL")
    u.add_argument("--client-id", default=env.get(cfg["client_id_env"]))
    e = sub.add_parser("exchange", help="exchange the code and store the refresh token as a GitHub secret")
    e.add_argument("--client-id", default=env.get(cfg["client_id_env"]))
    e.add_argument("--repo", help="owner/repo for gh (default: the current checkout)")
    e.add_argument("--verify", action="store_true", help="find or create the app-owned 01-generated folder")
    args = ap.parse_args(argv)
    if not args.client_id:
        raise SystemExit(f"--client-id or {cfg['client_id_env']} is required")

    if args.cmd == "url":
        print(consent_url(args.client_id))
        print("Open the URL, approve, then copy the full http://localhost/?code=… address and run the 'exchange' step.")
        return 0

    redact = Redactor()
    pasted = ask("Paste the redirect URL or code (hidden): ")
    code = extract_code(pasted)
    redact.add(code)
    secret = env.get(cfg["client_secret_env"]) or ask("OAuth client secret (hidden): ")
    redact.add(secret)
    if session is None:
        import requests
        session = requests.Session()
    tokens = exchange(session, cfg["token_url"], args.client_id, secret, code)
    redact.add(tokens.get("refresh_token"))
    redact.add(tokens.get("access_token"))
    set_secret(tokens["refresh_token"], args.repo, redact, run=run)
    print(f"Stored {SECRET_NAME} as a repository secret via gh (value not shown).")
    if args.verify:
        fid, how = ensure_generated_folder(session, cfg["api_base"], tokens.get("access_token", ""), cfg["generated_subfolder"])
        print(redact(f"App-owned folder '{cfg['generated_subfolder']}': {fid} ({how}). "
                     "Move it under PS-MAIN/media (DR-0060); optionally set drive.generated_folder_id in tools/config/ps-generate.json."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
