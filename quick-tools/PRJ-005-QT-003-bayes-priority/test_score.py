from score import beta_binomial_score, rank_merchants


def test_small_history_stays_near_prior():
    cold = beta_binomial_score(1, 1)
    warm = beta_binomial_score(40, 50)
    assert cold < warm


def test_rank_merchants():
    scores = rank_merchants(
        [
            {"merchant": "a", "label": "fraud"},
            {"merchant": "a", "label": "ok"},
            {"merchant": "b", "label": "ok"},
        ]
    )
    assert scores["a"] > scores["b"]
