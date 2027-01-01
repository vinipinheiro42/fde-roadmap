"""HTTP local que chama o redator Rust."""

from __future__ import annotations

import json
import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

BINARY = Path(__file__).resolve().parents[1] / "PRJ-049-rust-pii" / "target" / "release" / "prj049_pii"


def redact_with_rust(text: str) -> str:
    result = subprocess.run(
        [str(BINARY), "--stdin"],
        input=text,
        text=True,
        capture_output=True,
        check=True,
    )
    return result.stdout


class Handler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        if self.path != "/redact":
            self.send_error(404)
            return
        length = int(self.headers.get("Content-Length", "0"))
        body = json.loads(self.rfile.read(length) or b"{}")
        payload = json.dumps({"text": redact_with_rust(body.get("text", ""))}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format: str, *args) -> None:
        return


def main() -> None:
    HTTPServer(("127.0.0.1", 8099), Handler).serve_forever()


if __name__ == "__main__":
    main()
