from ingest import ingest


def test_copy_and_federated_return_same_harmonized_rows(tmp_path):
    copied = ingest("copy", tmp_path)
    federated = ingest("federated")
    assert len(copied) == 6
    assert copied == federated
    assert (tmp_path / "bronze.csv").exists()
    assert copied[0]["phone"].isdigit()
