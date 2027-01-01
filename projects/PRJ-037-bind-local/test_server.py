import json
import threading
from urllib.request import urlopen

from server import start


def test_health_listens_on_localhost():
    server = start()
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        host, port = server.server_address
        assert host == "127.0.0.1"
        payload = json.loads(urlopen(f"http://127.0.0.1:{port}/health").read())
        assert payload["bind"] == "127.0.0.1"
    finally:
        server.shutdown()
