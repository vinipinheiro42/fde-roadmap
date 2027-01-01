from src.uplift import drift, fit_tlearner, generate, uplift


def test_tlearner_scores_and_drift_flag():
    data = generate()
    control, treated = fit_tlearner(data)
    scores = uplift(control, treated, data["x"])
    assert len(scores) == 600
    assert drift(data["x"], generate(seed=13)["x"])["drift"] is False
    assert drift(data["x"], generate(seed=12, shift=0.8)["x"])["drift"] is True
