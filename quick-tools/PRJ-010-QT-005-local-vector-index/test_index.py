from index import VectorIndex


def test_vector_search_filters_role_before_ranking():
    idx = VectorIndex()
    idx.add("public", "prazo contestacao cartao", "attendant")
    idx.add("secret", "telefone cliente marina", "supervisor")
    hits = idx.search("telefone marina", "attendant")
    assert "secret" not in hits
    privileged = idx.search("telefone marina", "supervisor")
    assert "secret" in privileged
