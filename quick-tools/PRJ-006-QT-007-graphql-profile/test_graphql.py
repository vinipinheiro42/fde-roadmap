from graphql_query import execute


def test_query_returns_only_requested_fields():
    profile = {"profile_id": "P-1001", "full_name": "Marina Lopes", "phone": "11988881001"}
    got = execute("{ profile { profile_id full_name } }", profile)
    assert got == {"profile_id": "P-1001", "full_name": "Marina Lopes"}
    assert "phone" not in got
