from cache import ResponseCache


def test_second_call_hits_cache():
    cache = ResponseCache()
    calls = {"n": 0}

    def compute():
        calls["n"] += 1
        return "UNDER_REVIEW"

    assert cache.get_or_compute("dsp-1", compute) == "UNDER_REVIEW"
    assert cache.get_or_compute("dsp-1", compute) == "UNDER_REVIEW"
    assert calls["n"] == 1
    assert cache.hits == 1
