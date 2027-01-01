from schema import schema


def test_graphql_hides_phone_from_attendant():
    result = schema.execute_sync('{ profile(profileId: "P-1001", role: "attendant") { fullName phone } }')
    assert result.errors is None
    assert result.data["profile"]["fullName"] == "Marina Lopes"
    assert result.data["profile"]["phone"] is None


def test_graphql_shows_phone_to_supervisor():
    result = schema.execute_sync('{ profile(profileId: "P-1001", role: "supervisor") { phone } }')
    assert result.errors is None
    assert result.data["profile"]["phone"] == "11988881001"
