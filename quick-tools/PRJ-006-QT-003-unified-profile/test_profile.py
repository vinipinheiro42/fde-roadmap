from profile import agent_view, build_profiles


def test_agent_view_hides_contact_for_attendant():
    profiles = build_profiles({"11988881001": [{"full_name": "Marina Lopes", "email": "a@exemplo.test", "phone": "11988881001", "source": "loja"}]})
    attendant = agent_view(profiles[0], "attendant")
    supervisor = agent_view(profiles[0], "supervisor")
    assert "phone" not in attendant
    assert supervisor["phone"] == "11988881001"
