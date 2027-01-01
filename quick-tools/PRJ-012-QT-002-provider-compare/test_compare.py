from compare import compare


def test_compare_records_local_and_skips_bedrock():
    got = compare("status")
    assert got["bedrock"] == "nao chamado"
    assert got["local"]["text"]
    assert got["local"]["ms"] >= 0
