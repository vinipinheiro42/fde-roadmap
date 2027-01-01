from experiment import bayesian_mean, frequentist


def test_experiment_reads():
    freq = frequentist(60, 100, 70, 100)
    assert freq["delta"] == 0.1
    assert bayesian_mean(70, 100) > bayesian_mean(60, 100)
