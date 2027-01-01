"""Caso FDE de laboratorio: legado SOAP, evento, tool MCP e trace."""

from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path
from xml.etree import ElementTree as ET

from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter

ROOT = Path(__file__).resolve().parents[3]
STREAM = ROOT / "projects" / "PRJ-017-streaming"
if str(STREAM) not in sys.path:
    sys.path.insert(0, str(STREAM))

from src.pipeline import load  # noqa: E402

EXPORTER = InMemorySpanExporter()
PROVIDER = TracerProvider()
PROVIDER.add_span_processor(SimpleSpanProcessor(EXPORTER))
trace.set_tracer_provider(PROVIDER)
TRACER = trace.get_tracer("prj-039")


def soap_status(base_url: str, dispute_id: str) -> str:
    envelope = (
        "<Envelope><Body><GetDisputeStatusRequest>"
        f"<DisputeID>{dispute_id}</DisputeID>"
        "</GetDisputeStatusRequest></Body></Envelope>"
    ).encode()
    request = urllib.request.Request(base_url, data=envelope, method="POST")
    request.add_header("Content-Type", "application/soap+xml")
    with TRACER.start_as_current_span("legacy.soap"):
        with urllib.request.urlopen(request, timeout=2) as response:
            root = ET.fromstring(response.read())
    for node in root.iter():
        if node.tag.endswith("Status") and node.text:
            return node.text
    raise ValueError("status ausente")


def ingest(dispute_id: str, status: str, db_path: Path) -> int:
    message = json.dumps({"event_id": dispute_id, "amount": 1, "status": status})
    with TRACER.start_as_current_span("stream.ingest"):
        return load([message], db_path)


def lookup(base_url: str, dispute_id: str, db_path: Path) -> dict:
    with TRACER.start_as_current_span("case.lookup"):
        status = soap_status(base_url, dispute_id)
        rows = ingest(dispute_id, status, db_path)
    return {"dispute_id": dispute_id, "status": status, "rows": rows}


def span_names() -> list[str]:
    return [span.name for span in EXPORTER.get_finished_spans()]
