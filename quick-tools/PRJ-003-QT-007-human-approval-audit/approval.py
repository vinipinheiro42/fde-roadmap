"""Aprovacao humana com trilha encadeada por hash.

A proposta nao executa sozinha. Aprovar duas vezes nao duplica o efeito.
"""

from __future__ import annotations

import hashlib
import json
from typing import Dict, List


class ApprovalLedger:
    def __init__(self) -> None:
        self.proposals: Dict[str, dict] = {}
        self.chain: List[dict] = []

    def _hash(self, payload: dict, prev: str) -> str:
        raw = json.dumps({"prev": prev, "payload": payload}, sort_keys=True).encode("utf-8")
        return hashlib.sha256(raw).hexdigest()

    def _append(self, event: str, payload: dict) -> dict:
        prev = self.chain[-1]["hash"] if self.chain else "genesis"
        entry = {"event": event, "payload": payload, "prev": prev}
        entry["hash"] = self._hash(payload | {"event": event}, prev)
        self.chain.append(entry)
        return entry

    def propose(self, proposal: dict) -> dict:
        pid = proposal["proposal_id"]
        self.proposals[pid] = dict(proposal, status="PENDING_APPROVAL", executed=False)
        self._append("propose", {"proposal_id": pid})
        return self.proposals[pid]

    def approve(self, proposal_id: str, approver: str) -> dict:
        rec = self.proposals[proposal_id]
        if rec["executed"]:
            self._append("approve_duplicate_ignored", {"proposal_id": proposal_id, "approver": approver})
            return rec
        rec["status"] = "APPROVED"
        rec["executed"] = True
        rec["approver"] = approver
        self._append("approve", {"proposal_id": proposal_id, "approver": approver})
        return rec

    def verify_chain(self) -> bool:
        prev = "genesis"
        for entry in self.chain:
            payload = dict(entry["payload"])
            payload["event"] = entry["event"]
            if entry["prev"] != prev:
                return False
            if entry["hash"] != self._hash(payload, prev):
                return False
            prev = entry["hash"]
        return True
