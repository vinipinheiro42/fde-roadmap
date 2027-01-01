import json
import threading
from urllib.error import HTTPError
from urllib.request import urlopen

from services import start


def test_gateway_joins_two_services():
    servers = start()
    threads = [threading.Thread(target=s.serve_forever, daemon=True) for s in servers]
    for thread in threads:
        thread.start()
    try:
        port = servers[2].server_address[1]
        payload = json.loads(urlopen(f"http://127.0.0.1:{port}/").read())
        assert payload["attend"]["service"] == "atendimento"
        assert payload["billing"]["amount"] == 120
    finally:
        for server in servers:
            server.shutdown()


def test_gateway_returns_503_when_billing_stops():
    servers = start()
    threads = [threading.Thread(target=s.serve_forever, daemon=True) for s in servers]
    for thread in threads:
        thread.start()
    servers[1].shutdown()
    try:
        port = servers[2].server_address[1]
        try:
            urlopen(f"http://127.0.0.1:{port}/")
            raise AssertionError("gateway deveria falhar")
        except HTTPError as exc:
            assert exc.code == 503
    finally:
        servers[0].shutdown()
        servers[2].shutdown()
