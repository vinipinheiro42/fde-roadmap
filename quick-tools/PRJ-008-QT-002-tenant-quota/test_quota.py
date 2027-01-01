from quota import Quota


def test_noisy_neighbor_is_limited_without_blocking_other_tenant():
    quota = Quota(2)
    assert quota.allow("bank-a")
    assert quota.allow("bank-a")
    assert quota.allow("bank-a") is False
    assert quota.allow("bank-b") is True
