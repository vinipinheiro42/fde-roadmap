import json
import urllib.error
import urllib.request
from xml.etree import ElementTree as ET

from simulator import DEFAULT_DISPUTES, SimulatorState, parse_dispute_id, serve, soap_response


def _post(url: str, body: bytes) -> tuple[int, bytes]:
    req = urllib.request.Request(url, data=body, method="POST")
    req.add_header("Content-Type", "application/soap+xml")
    try:
        with urllib.request.urlopen(req, timeout=2) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()


def test_parse_and_success_response():
    envelope = (
        b"<Envelope><Body><GetDisputeStatusRequest>"
        b"<DisputeID>DSP-2026-001</DisputeID>"
        b"</GetDisputeStatusRequest></Body></Envelope>"
    )
    assert parse_dispute_id(envelope) == "DSP-2026-001"
    xml = soap_response("DSP-2026-001", DEFAULT_DISPUTES["DSP-2026-001"])
    root = ET.fromstring(xml)
    kinds = [n.text for n in root.iter() if n.tag.endswith("Kind")]
    assert kinds == ["FRAUD_UNAUTHORIZED"]


def test_server_returns_status_and_can_fail():
    state = SimulatorState(dict(DEFAULT_DISPUTES))
    server = serve("127.0.0.1", 18090, state)
    try:
        envelope = (
            b"<Envelope><Body><GetDisputeStatusRequest>"
            b"<DisputeID>DSP-2026-002</DisputeID>"
            b"</GetDisputeStatusRequest></Body></Envelope>"
        )
        code, body = _post("http://127.0.0.1:18090/soap", envelope)
        assert code == 200
        assert b"WAITING_DOCS" in body
        assert b"COMMERCIAL" in body

        state.configure(fail=True)
        code, _ = _post("http://127.0.0.1:18090/soap", envelope)
        assert code == 500

        state.configure(fail=False, unavailable=True)
        code, _ = _post("http://127.0.0.1:18090/soap", envelope)
        assert code == 503
    finally:
        server.shutdown()
        server.server_close()


def test_unknown_dispute_is_404():
    state = SimulatorState(dict(DEFAULT_DISPUTES))
    server = serve("127.0.0.1", 18091, state)
    try:
        envelope = (
            b"<Envelope><Body><GetDisputeStatusRequest>"
            b"<DisputeID>DSP-MISSING</DisputeID>"
            b"</GetDisputeStatusRequest></Body></Envelope>"
        )
        code, _ = _post("http://127.0.0.1:18091/soap", envelope)
        assert code == 404
    finally:
        server.shutdown()
        server.server_close()
