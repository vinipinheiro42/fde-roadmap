"""Simulador SOAP do legado de contestacoes de cartao.

Sobe um servidor HTTP local que aceita GetDisputeStatusRequest e devolve XML.
Atraso, erro e indisponibilidade sao configuraveis para o laboratorio de Day 2.
"""

from __future__ import annotations

import argparse
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Dict
from xml.etree import ElementTree as ET


DEFAULT_DISPUTES = {
    "DSP-2026-001": {
        "status": "UNDER_REVIEW",
        "kind": "FRAUD_UNAUTHORIZED",
        "opened_at": "2026-11-02",
        "due_at": "2026-12-02",
    },
    "DSP-2026-002": {
        "status": "WAITING_DOCS",
        "kind": "COMMERCIAL",
        "opened_at": "2026-10-15",
        "due_at": "2026-11-14",
    },
    "DSP-2026-003": {
        "status": "EXPIRED",
        "kind": "COMMERCIAL",
        "opened_at": "2026-08-01",
        "due_at": "2026-08-31",
    },
}


class SimulatorState:
    def __init__(self, disputes: Dict[str, dict], delay_ms: int = 0, fail: bool = False, unavailable: bool = False) -> None:
        self.disputes = disputes
        self.delay_ms = delay_ms
        self.fail = fail
        self.unavailable = unavailable
        self.lock = threading.Lock()

    def snapshot(self) -> tuple[Dict[str, dict], int, bool, bool]:
        with self.lock:
            return dict(self.disputes), self.delay_ms, self.fail, self.unavailable

    def configure(self, delay_ms: int | None = None, fail: bool | None = None, unavailable: bool | None = None) -> None:
        with self.lock:
            if delay_ms is not None:
                self.delay_ms = delay_ms
            if fail is not None:
                self.fail = fail
            if unavailable is not None:
                self.unavailable = unavailable


def load_disputes(path: Path | None) -> Dict[str, dict]:
    if path is None or not path.exists():
        return dict(DEFAULT_DISPUTES)
    payload = json.loads(path.read_text(encoding="utf-8"))
    return {row["dispute_id"]: row for row in payload}


def _local(tag: str) -> str:
    return tag.split("}", 1)[-1]


def parse_dispute_id(xml_body: bytes) -> str:
    root = ET.fromstring(xml_body)
    for node in root.iter():
        if _local(node.tag) == "DisputeID" and node.text:
            return node.text.strip()
    raise ValueError("DisputeID ausente no envelope SOAP")


def soap_response(dispute_id: str, rec: dict) -> bytes:
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        "<Envelope><Body><GetDisputeStatusResponse>"
        f"<DisputeID>{dispute_id}</DisputeID>"
        f"<Status>{rec['status']}</Status>"
        f"<Kind>{rec['kind']}</Kind>"
        f"<OpenedAt>{rec['opened_at']}</OpenedAt>"
        f"<DueAt>{rec['due_at']}</DueAt>"
        "</GetDisputeStatusResponse></Body></Envelope>"
    )
    return xml.encode("utf-8")


def make_handler(state: SimulatorState):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args) -> None:  # noqa: A003
            return

        def do_GET(self) -> None:  # noqa: N802
            if self.path == "/health":
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(b'{"status":"ok"}')
                return
            if self.path == "/admin/config":
                disputes, delay_ms, fail, unavailable = state.snapshot()
                body = json.dumps(
                    {
                        "delay_ms": delay_ms,
                        "fail": fail,
                        "unavailable": unavailable,
                        "dispute_count": len(disputes),
                    }
                ).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(body)
                return
            self.send_error(404)

        def do_POST(self) -> None:  # noqa: N802
            if self.path == "/admin/config":
                length = int(self.headers.get("Content-Length", "0"))
                payload = json.loads(self.rfile.read(length) or b"{}")
                state.configure(
                    delay_ms=payload.get("delay_ms"),
                    fail=payload.get("fail"),
                    unavailable=payload.get("unavailable"),
                )
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(b'{"updated":true}')
                return

            if self.path not in ("/soap", "/"):
                self.send_error(404)
                return

            disputes, delay_ms, fail, unavailable = state.snapshot()
            if delay_ms:
                time.sleep(delay_ms / 1000.0)
            if unavailable:
                self.send_error(503, "legacy unavailable")
                return
            if fail:
                self.send_error(500, "legacy internal error")
                return

            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length)
            try:
                dispute_id = parse_dispute_id(raw)
            except (ET.ParseError, ValueError):
                self.send_error(400, "invalid soap")
                return

            rec = disputes.get(dispute_id)
            if rec is None:
                self.send_error(404, "dispute not found")
                return

            body = soap_response(dispute_id, rec)
            self.send_response(200)
            self.send_header("Content-Type", "application/soap+xml; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    return Handler


def serve(host: str, port: int, state: SimulatorState) -> ThreadingHTTPServer:
    server = ThreadingHTTPServer((host, port), make_handler(state))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


def main() -> None:
    parser = argparse.ArgumentParser(description="Simulador SOAP de contestacoes")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8090)
    parser.add_argument("--data", type=Path, default=None)
    parser.add_argument("--delay-ms", type=int, default=0)
    parser.add_argument("--fail", action="store_true")
    parser.add_argument("--unavailable", action="store_true")
    args = parser.parse_args()

    state = SimulatorState(
        load_disputes(args.data),
        delay_ms=args.delay_ms,
        fail=args.fail,
        unavailable=args.unavailable,
    )
    server = ThreadingHTTPServer((args.host, args.port), make_handler(state))
    print(f"soap simulator on http://{args.host}:{args.port}/soap", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
