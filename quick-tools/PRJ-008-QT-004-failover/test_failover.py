from failover import promote, replicate, restore


def test_promote_replica_and_restore_backup(tmp_path):
    primary = tmp_path / "primary.json"
    replica = tmp_path / "replica.json"
    backup = tmp_path / "backup.json"
    primary.write_text('{"case":"ok"}', encoding="utf-8")
    backup.write_text(primary.read_text(encoding="utf-8"), encoding="utf-8")
    replicate(primary, replica)
    primary.write_text('{"case":"lost"}', encoding="utf-8")
    assert promote(replica)["case"] == "ok"
    restore(backup, primary)
    assert primary.read_text(encoding="utf-8") == '{"case":"ok"}'
