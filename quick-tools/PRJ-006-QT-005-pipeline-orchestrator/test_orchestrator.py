from orchestrator import run


def test_pipeline_builds_profiles():
    result = run("federated")
    assert result["rows"] == 6
    assert result["quality"]["profiles"] == 3
    assert len(result["profiles"]) == 3
