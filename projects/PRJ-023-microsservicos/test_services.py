import json
import threading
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
