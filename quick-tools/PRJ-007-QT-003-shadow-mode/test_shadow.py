from shadow import compare


def test_shadow_never_acts():
    result = compare("status UNDER_REVIEW", "status UNDER_REVIEW")
    assert result["match"] is True
    assert result["acted"] is False
