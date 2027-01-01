from cases import cross_read


def test_cross_tenant_read_does_not_leak():
    assert cross_read("bank-a", "bank-b") is False
