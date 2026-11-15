#!/usr/bin/env python3
"""gdrive_oauth_setup.py — one-time OAuth consent for the PS-MAIN Drive uploads (DR-0055, PS-MAIN-T-0012).

The Principal runs this once on their own machine (needs `gh` logged in to the repository).

  1. python3 tools/gdrive_oauth_setup.py url --client-id <OAuth desktop client ID>
       prints the consent URL (installed-app flow, redirect http://localhost, offline access).
       Open it, consent, and copy the full http://localhost/?code=… address from the browser bar
       (the page itself will not load — that is expected).
  2. python3 tools/gdrive_oauth_setup.py exchange --client-id <ID> --repo <owner/repo> [--verify]
       asks (hidden input) for the pasted redirect URL or code, and for the client secret unless
       GDRIVE_CLIENT_SECRET is set; exchanges them for tokens and pipes the refresh token straight
       into `gh secret set GDRIVE_REFRESH_TOKEN` via stdin. The token is never printed or written.
       --verify lists the NAMES of the media folder's children with the fresh access token.

Secrets: the client secret is never accepted as a command-line argument (shell history); the
refresh and access tokens exist only in memory (L5§6). Requires `requests`.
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

CONFIG = Path(__file__).resolve().parent / "config" / "ps-generate.json"
AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
SCOPE = "https://www.googleapis.com/auth/drive"
REDIRECT = "http://localhost"
SECRET_NAME = "GDRIVE_REFRESH_TOKEN"


def consent_url(client_id: str, redirect: str = REDIRECT, scope: str = SCOPE) -> str:
    q = {"client_id": client_id, "redirect_uri": redirect, "response_type": "code", "scope": scope,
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


def set_secret(token: str, repo: str | None, run: Callable = subprocess.run) -> None:
    cmd = ["gh", "secret", "set", SECRET_NAME]
    if repo:
        cmd += ["--repo", repo]
    res = run(cmd, input=token, text=True, capture_output=True)
    if res.returncode != 0:
        raise SystemExit(f"`gh secret set` failed (exit {res.returncode}); is gh logged in with access to the repo?")


def list_children(session, api_base: str, access_token: str, folder_id: str) -> list[str]:
    resp = session.get(api_base + "/files", timeout=60, headers={"Authorization": f"Bearer {access_token}"},
                       params={"q": f"'{folder_id}' in parents and trashed = false", "fields": "files(name)",
                               "supportsAllDrives": "true", "includeItemsFromAllDrives": "true"})
    if resp.status_code != 200:
        raise SystemExit(f"verification failed: HTTP {resp.status_code}")
    return sorted(f["name"] for f in resp.json().get("files", []))


def main(argv: list[str] | None = None, *, session=None, run: Callable = subprocess.run,
         ask: Callable = getpass.getpass, env: dict | None = None) -> int:
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))["drive"]
    env = dict(os.environ) if env is None else env
    ap = argparse.ArgumentParser(description="One-time Google Drive OAuth setup for PS-MAIN (DR-0055)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    u = sub.add_parser("url", help="print the consent URL")
    u.add_argument("--client-id", default=env.get(cfg["client_id_env"]))
    e = sub.add_parser("exchange", help="exchange the code and store the refresh token as a GitHub secret")
    e.add_argument("--client-id", default=env.get(cfg["client_id_env"]))
    e.add_argument("--repo", help="owner/repo for gh (default: the current checkout)")
    e.add_argument("--verify", action="store_true", help="list the media folder's children names")
    args = ap.parse_args(argv)
    if not args.client_id:
        raise SystemExit(f"--client-id or {cfg['client_id_env']} is required")

    if args.cmd == "url":
        print(consent_url(args.client_id))
        print("Open the URL, approve, then copy the full http://localhost/?code=… address and run the 'exchange' step.")
        return 0

    pasted = ask("Paste the redirect URL or code (hidden): ")
    code = extract_code(pasted)
    secret = env.get(cfg["client_secret_env"]) or ask("OAuth client secret (hidden): ")
    if session is None:
        import requests
        session = requests.Session()
    tokens = exchange(session, cfg["token_url"], args.client_id, secret, code)
    set_secret(tokens["refresh_token"], args.repo, run=run)
    print(f"Stored {SECRET_NAME} as a repository secret via gh (value not shown).")
    if args.verify:
        names = list_children(session, cfg["api_base"], tokens.get("access_token", ""), cfg["media_folder_id"])
        print(f"Media folder children ({len(names)}): " + ", ".join(names))
        if cfg["generated_subfolder"] not in names:
            print(f"WARNING: no '{cfg['generated_subfolder']}' folder found — the runner will refuse to start.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
