from replay import replay, save_trace


def test_replay_returns_same_steps(tmp_path):
    path = tmp_path / "trace.json"
    save_trace(path, ["guard", "route", "tool"])
    assert replay(path) == ["guard", "route", "tool"]
