from job import count_by_source


def test_spark_counts_sources():
    got = count_by_source([("loja", "1"), ("loja", "2"), ("app", "3")])
    assert got == {"loja": 2, "app": 1}
