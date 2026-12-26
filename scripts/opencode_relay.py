#!/usr/bin/env python3
"""Minimal local OpenAI-compatible relay for OpenCode Go.

Horizon talks to this relay at http://127.0.0.1:8765/v1. The relay forwards
chat completions to OpenCode Go and adds the OAuth token plus the
``x-opencode-session`` header that OpenCode Go requires.

Local runs reuse the current OpenCode login via ``opencode auth export``.
CI runs can provide ``OPENCODE_ACCESS_TOKEN`` directly in the environment.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib import error, request

UPSTREAM = os.environ.get(
    "OPENCODE_RELAY_UPSTREAM",
    "https://opencode.ai/inference/go/openai/v1/chat/completions",
)
HOST = os.environ.get("OPENCODE_RELAY_HOST", "127.0.0.1")
PORT = int(os.environ.get("OPENCODE_RELAY_PORT", "8765"))
SESSION_ID = os.environ.get("OPENCODE_SESSION_ID", "horizon-news-radar")
ORG_ID = os.environ.get("OPENCODE_ORG_ID", "").strip()
USER_AGENT = "horizon-news-radar/1.0"

_token_lock = threading.Lock()
_cached_token: str | None = None


def _export_local_token() -> str:
    """Read the active OpenCode OAuth access token from the local CLI."""
    try:
        proc = subprocess.run(
            "opencode auth export",
            shell=True,
            capture_output=True,
            text=True,
            timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise RuntimeError(f"Could not run 'opencode auth export': {exc}") from exc
    if proc.returncode != 0:
        raise RuntimeError(
            f"'opencode auth export' failed with exit code {proc.returncode}"
        )
    try:
        items = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError("Could not parse 'opencode auth export' output") from exc
    for item in items if isinstance(items, list) else []:
        if item.get("integrationID") == "opencode" and item.get("active", True):
            access = (item.get("value") or {}).get("access")
            if access:
                return str(access)
    raise RuntimeError("No active OpenCode login found; run 'opencode auth login' first")


def get_token(force: bool = False) -> str:
    """Return the OpenCode access token, refreshing the local cache if asked."""
    env_token = os.environ.get("OPENCODE_ACCESS_TOKEN", "").strip()
    if env_token:
        return env_token
    global _cached_token
    with _token_lock:
        if force or not _cached_token:
            _cached_token = _export_local_token()
        return _cached_token


def _upstream_request(payload: bytes, token: str) -> tuple[int, str, bytes]:
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "User-Agent": USER_AGENT,
        "x-opencode-session": SESSION_ID,
    }
    if ORG_ID:
        headers["x-opencode-org-id"] = ORG_ID
    req = request.Request(UPSTREAM, data=payload, headers=headers, method="POST")
    try:
        with request.urlopen(req, timeout=600) as resp:
            return resp.status, resp.headers.get("Content-Type", "application/json"), resp.read()
    except error.HTTPError as exc:
        body = exc.read()
        ctype = exc.headers.get("Content-Type", "application/json") if exc.headers else "application/json"
        return exc.code, ctype, body


class RelayHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt: str, *args) -> None:  # noqa: N802 - stdlib hook
        sys.stderr.write(f"[relay] {time.strftime('%Y-%m-%d %H:%M:%S')} {fmt % args}\n")
        sys.stderr.flush()

    def _send(self, status: int, body: bytes, content_type: str = "application/json") -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        if self.path.rstrip("/") == "/health":
            self._send(200, b'{"ok":true}')
            return
        if self.path.rstrip("/") in ("/v1/models", "/models"):
            body = json.dumps(
                {
                    "object": "list",
                    "data": [
                        {
                            "id": os.environ.get("OPENCODE_RELAY_MODEL", "deepseek-v4.1-flash"),
                            "object": "model",
                        }
                    ],
                }
            ).encode("utf-8")
            self._send(200, body)
            return
        self._send(404, b'{"error":{"message":"Only /health and /v1/chat/completions are supported"}}')

    def do_POST(self) -> None:  # noqa: N802
        path = self.path.split("?", 1)[0].rstrip("/")
        if path not in ("/v1/chat/completions", "/chat/completions"):
            self._send(404, b'{"error":{"message":"Only /v1/chat/completions is supported"}}')
            return
        length = int(self.headers.get("Content-Length") or 0)
        payload = self.rfile.read(length) if length else b""
        try:
            token = get_token()
            status, ctype, body = _upstream_request(payload, token)
            if status == 401 and not os.environ.get("OPENCODE_ACCESS_TOKEN", "").strip():
                status, ctype, body = _upstream_request(payload, get_token(force=True))
        except Exception as exc:  # noqa: BLE001 - report relay failures as JSON
            self.log_message("relay error: %s", exc)
            body = json.dumps({"error": {"message": str(exc)}}).encode("utf-8")
            self._send(502, body)
            return
        self._send(status, body, ctype)


def main() -> None:
    server = ThreadingHTTPServer((HOST, PORT), RelayHandler)
    server.daemon_threads = True
    print(f"OpenCode relay listening on http://{HOST}:{PORT}/v1 (upstream: {UPSTREAM})", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
