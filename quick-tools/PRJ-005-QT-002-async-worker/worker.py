"""Aceite 202, retry com backoff curto e DLQ em memoria."""

from __future__ import annotations

import time
from typing import Callable, Dict, List


class AsyncWorker:
    def __init__(self, retries: int = 2) -> None:
        self.retries = retries
        self.jobs: Dict[str, dict] = {}
        self.dlq: List[dict] = []

    def submit(self, job_id: str, payload: dict) -> dict:
        self.jobs[job_id] = {"status": "accepted", "payload": payload, "attempts": 0}
        return {"status_code": 202, "job_id": job_id}

    def run(self, job_id: str, handler: Callable[[dict], None]) -> dict:
        job = self.jobs[job_id]
        last_error = None
        for attempt in range(1, self.retries + 2):
            job["attempts"] = attempt
            try:
                handler(job["payload"])
                job["status"] = "done"
                return job
            except Exception as exc:  # noqa: BLE001
                last_error = str(exc)
                time.sleep(0.01 * attempt)
        job["status"] = "failed"
        job["error"] = last_error
        self.dlq.append(job)
        return job
