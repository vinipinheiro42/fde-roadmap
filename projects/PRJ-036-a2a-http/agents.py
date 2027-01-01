"""Dois agentes HTTP locais trocam uma tarefa. Nao usa a2a-sdk."""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import Request, urlopen


def _agent(name: str, artifact: dict):
    class Agent(BaseHTTPRequestHandler):
        def do_POST(self):
            length = int(self.headers.get("Content-Length", "0"))
            task = json.loads(self.rfile.read(length))
            body = json.dumps({"agent": name, "task_id": task["task_id"], "artifact": artifact}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, fmt, *args):
            return

    server = ThreadingHTTPServer(("127.0.0.1", 0), Agent)
    return server


def start():
    attend = _agent("attend", {"status": "UNDER_REVIEW"})
    collect = _agent("collect", {"overdue": True})
    return attend, collect


def send(port: int, task_id: str) -> dict:
    request = Request(
        f"http://127.0.0.1:{port}/task",
        data=json.dumps({"task_id": task_id}).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    return json.loads(urlopen(request).read())
