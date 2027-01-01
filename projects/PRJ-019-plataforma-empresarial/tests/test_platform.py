from src.platform import Platform


def test_quota_and_unknown_tenant():
    platform = Platform()
    assert platform.open_case("seguradora-lab", "c1") == "accepted"
    assert platform.open_case("seguradora-lab", "c2") == "quota"
    assert platform.health()["status"] == "ok"
    assert platform.export_audit()[0]["result"] == "accepted"
    try:
        platform.open_case("outro", "c3")
        raise AssertionError("tenant desconhecido deveria falhar")
    except KeyError:
        pass


def test_tenant_cannot_see_another_tenant_case():
    platform = Platform()
    platform.open_case("banco-lab", "b1")
    platform.open_case("seguradora-lab", "s1")
    assert platform.list_cases("banco-lab") == ["b1"]
    assert platform.list_cases("seguradora-lab") == ["s1"]
    assert platform.health()["regions"]["banco-lab"] == "onprem"
    assert platform.health()["regions"]["seguradora-lab"] == "vpc"
