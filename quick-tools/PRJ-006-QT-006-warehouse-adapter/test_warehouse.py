from warehouse import count_profiles, load_profiles


def test_duckdb_counts_profiles():
    conn = load_profiles(
        [
            {"profile_id": "P-1", "full_name": "A", "record_count": 2},
            {"profile_id": "P-2", "full_name": "B", "record_count": 1},
        ]
    )
    assert count_profiles(conn) == 2
