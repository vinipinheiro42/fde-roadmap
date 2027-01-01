"""API HTTP local da consulta de contestacao. Laboratorio, sem autenticacao de producao."""

from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from dispute_client import AdapterDisputeClient, DirectSoapDisputeClient
from orchestrator import AttendRequest, build_lab_orchestrator

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent


def make_handler(orch):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args) -> None:  # noqa: A003
            return

        def do_GET(self) -> None:  # noqa: N802
            if self.path == "/health":
                self._json(200, {"status": "ok"})
                return
            if self.path == "/metrics":
                self._json(200, orch.metrics.snapshot() | {"alerts": orch.metrics.alerts()})
                return
            self.send_error(404)

        def do_POST(self) -> None:  # noqa: N802
            if self.path != "/v1/attend":
                self.send_error(404)
                return
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length) or b"{}")
            user_id = self.headers.get("X-User-Id") or payload.get("user_id")
            if not user_id:
                self._json(400, {"error": "missing_user"})
                return
            resp = orch.handle(
                AttendRequest(
                    question=payload.get("question", ""),
                    user_id=user_id,
                    customer_id=payload.get("customer_id"),
                    dispute_id=payload.get("dispute_id"),
                )
            )
            self._json(
                200,
                {
                    "answer": resp.answer,
                    "tools_called": resp.tools_called,
                    "citations": resp.citations,
                    "degraded_mode": resp.degraded_mode,
                    "rls_denied": resp.rls_denied,
                    "fraud": resp.fraud,
                    "latency_ms": resp.latency_ms,
                },
            )

        def _json(self, code: int, payload: dict) -> None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    return Handler


def main() -> None:
    db_path = Path(os.getenv("DB_PATH", PROJECT / "data" / "contestacao.db"))
    adapter = os.getenv("ADAPTER_URL")
    soap = os.getenv("SOAP_URL", "http://127.0.0.1:8090/soap")
    client = AdapterDisputeClient(adapter) if adapter else DirectSoapDisputeClient(soap)
    orch = build_lab_orchestrator(db_path, client)
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "8080"))
    server = ThreadingHTTPServer((host, port), make_handler(orch))
    print(f"attend api on http://{host}:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
