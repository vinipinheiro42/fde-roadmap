"""API local que devolve a probabilidade do champion."""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from ops import fit, generate

MODEL = fit(*generate(400, 1))


class Handler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length", "0"))
        body = json.loads(self.rfile.read(length) or b"{}")
        prob = float(MODEL.predict_proba([[body.get("x", 0.0)]])[0, 1])
        payload = json.dumps({"probability": round(prob, 3)}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format: str, *args) -> None:
        return


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8100), Handler).serve_forever()
