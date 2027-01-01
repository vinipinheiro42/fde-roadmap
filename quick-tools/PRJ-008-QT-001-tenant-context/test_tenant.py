from tenant import read_logical, read_physical, write_physical


def test_logical_and_physical_isolation(tmp_path):
    assert read_logical("bank-a")[0]["note"] == "caso A"
    assert all(row["note"] != "caso B" for row in read_logical("bank-a"))
    write_physical(tmp_path, "bank-reg", [{"id": "9", "note": "regulado"}])
    assert read_physical(tmp_path, "bank-a") == []
    assert read_physical(tmp_path, "bank-reg")[0]["id"] == "9"
