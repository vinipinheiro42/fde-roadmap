from pack import list_clients, load_client


def test_lists_two_fictional_clients():
    assert list_clients() == ["banco-aurora", "cooperativa-serra-azul"]


def test_second_client_only_changes_config():
    bank = load_client("banco-aurora")
    coop = load_client("cooperativa-serra-azul")
    assert bank["id_prefix"] == "AUR"
    assert coop["id_prefix"] == "SER"
    assert bank["policy_state_filter"] == coop["policy_state_filter"]
    assert bank["portfolios"] == coop["portfolios"]
