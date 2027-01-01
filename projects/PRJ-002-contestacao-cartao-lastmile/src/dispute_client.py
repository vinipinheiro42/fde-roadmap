"""Cliente HTTP do adapter Go e cliente SOAP direto para o laboratorio."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Optional
from xml.etree import ElementTree as ET


@dataclass
class DisputeStatus:
    dispute_id: str
    status: str
    kind: str
    opened_at: str
    due_at: str
    degraded: bool = False
    fallback_reason: Optional[str] = None


class AdapterDisputeClient:
    def __init__(self, base_url: str, timeout: float = 1.5) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def get_status(self, dispute_id: str) -> DisputeStatus:
        req = urllib.request.Request(f"{self.base_url}/v1/disputes/{dispute_id}")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return DisputeStatus(dispute_id, "NOT_FOUND", "", "", "", False, "not_found")
            body = exc.read().decode("utf-8")
            try:
                payload = json.loads(body)
            except json.JSONDecodeError:
                payload = {}
            return DisputeStatus(
                dispute_id,
                "UNAVAILABLE",
                "",
                "",
                "",
                True,
                payload.get("message", f"http_{exc.code}"),
            )
        except (urllib.error.URLError, TimeoutError) as exc:
            return DisputeStatus(dispute_id, "UNAVAILABLE", "", "", "", True, str(exc))

        if payload.get("fallback"):
            return DisputeStatus(dispute_id, "UNAVAILABLE", "", "", "", True, payload.get("message"))
        return DisputeStatus(
            dispute_id=payload["dispute_id"],
            status=payload["status"],
            kind=payload["kind"],
            opened_at=payload["opened_at"],
            due_at=payload["due_at"],
        )


class DirectSoapDisputeClient:
    def __init__(self, soap_url: str, timeout: float = 1.5) -> None:
        self.soap_url = soap_url
        self.timeout = timeout

    def get_status(self, dispute_id: str) -> DisputeStatus:
        envelope = (
            "<Envelope><Body><GetDisputeStatusRequest>"
            f"<DisputeID>{dispute_id}</DisputeID>"
            "</GetDisputeStatusRequest></Body></Envelope>"
        ).encode("utf-8")
        req = urllib.request.Request(self.soap_url, data=envelope, method="POST")
        req.add_header("Content-Type", "application/soap+xml")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return DisputeStatus(dispute_id, "NOT_FOUND", "", "", "", False, "not_found")
            return DisputeStatus(dispute_id, "UNAVAILABLE", "", "", "", True, f"http_{exc.code}")
        except (urllib.error.URLError, TimeoutError) as exc:
            return DisputeStatus(dispute_id, "UNAVAILABLE", "", "", "", True, str(exc))

        root = ET.fromstring(raw)
        fields = {node.tag.split('}', 1)[-1]: (node.text or "") for node in root.iter()}
        return DisputeStatus(
            dispute_id=fields.get("DisputeID", dispute_id),
            status=fields.get("Status", ""),
            kind=fields.get("Kind", ""),
            opened_at=fields.get("OpenedAt", ""),
            due_at=fields.get("DueAt", ""),
        )


class StaticDisputeClient:
    def __init__(self, records: dict, degraded: bool = False) -> None:
        self.records = records
        self.degraded = degraded

    def get_status(self, dispute_id: str) -> DisputeStatus:
        if self.degraded:
            return DisputeStatus(dispute_id, "UNAVAILABLE", "", "", "", True, "legacy_down")
        rec = self.records.get(dispute_id)
        if rec is None:
            return DisputeStatus(dispute_id, "NOT_FOUND", "", "", "", False, "not_found")
        return DisputeStatus(
            dispute_id=dispute_id,
            status=rec["status"],
            kind=rec["kind"],
            opened_at=rec["opened_at"],
            due_at=rec["due_at"],
        )
