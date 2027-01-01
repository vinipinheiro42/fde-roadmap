"""Sobe um HTTP so em 127.0.0.1. Nao e deploy em VPC."""

from __future__ import annotations

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Health(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b'{"status":"ok","bind":"127.0.0.1"}'
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        return


def start() -> ThreadingHTTPServer:
    return ThreadingHTTPServer(("127.0.0.1", 0), Health)
