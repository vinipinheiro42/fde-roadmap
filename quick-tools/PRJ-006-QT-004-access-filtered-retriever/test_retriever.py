from retriever import search


def test_attendant_does_not_see_phone_doc():
    hits = search("Marina telefone", "attendant")
    assert all(h["id"] != "d2" for h in hits)
    privileged = search("telefone", "supervisor")
    assert any(h["id"] == "d2" for h in privileged)
