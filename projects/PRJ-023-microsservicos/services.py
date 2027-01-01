"""Dois servicos locais e um gateway. Portas escolhidas pelo teste."""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import URLError
from urllib.request import urlopen


def _serve(handler):
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    return server


class Attend(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({"service": "atendimento", "case_id": "DSP-001"}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        return


class Billing(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({"service": "cobranca", "amount": 120}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        return


def gateway_handler(attend_port: int, billing_port: int):
    class Gateway(BaseHTTPRequestHandler):
        def do_GET(self):
            try:
                attend = json.loads(urlopen(f"http://127.0.0.1:{attend_port}/case", timeout=1).read())
                billing = json.loads(urlopen(f"http://127.0.0.1:{billing_port}/balance", timeout=1).read())
            except (URLError, OSError, TimeoutError):
                body = json.dumps({"error": "servico indisponivel"}).encode()
                self.send_response(503)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(body)
                return
            body = json.dumps({"attend": attend, "billing": billing}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, fmt, *args):
            return

    return Gateway


def start():
    attend = _serve(Attend)
    billing = _serve(Billing)
    gateway = _serve(gateway_handler(attend.server_address[1], billing.server_address[1]))
    return attend, billing, gateway
