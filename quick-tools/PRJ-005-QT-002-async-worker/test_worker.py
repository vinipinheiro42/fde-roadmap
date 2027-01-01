from worker import AsyncWorker


def test_202_then_done():
    worker = AsyncWorker()
    ack = worker.submit("j1", {"x": 1})
    assert ack["status_code"] == 202
    job = worker.run("j1", lambda p: None)
    assert job["status"] == "done"


def test_retry_then_dlq():
    worker = AsyncWorker(retries=1)

    def boom(_payload):
        raise RuntimeError("nope")

    worker.submit("j2", {})
    job = worker.run("j2", boom)
    assert job["status"] == "failed"
    assert worker.dlq
