from metrics import MetricsRegistry


def test_snapshot_and_alerts_on_degraded_burst():
    reg = MetricsRegistry()
    for _ in range(7):
        reg.observe("attend", latency_ms=40.0, degraded=True)
    for _ in range(3):
        reg.observe("attend", latency_ms=35.0, degraded=False)
    snap = reg.snapshot()
    assert snap["requests"] == 10
    assert snap["degraded_rate"] == 0.7
    assert "degraded_mode_high" in reg.alerts()


def test_no_alert_on_healthy_traffic():
    reg = MetricsRegistry()
    for _ in range(5):
        reg.observe("attend", latency_ms=20.0)
    assert reg.alerts() == []
