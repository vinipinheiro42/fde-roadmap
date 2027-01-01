from approval import ApprovalLedger


def test_approve_once_and_chain_holds():
    ledger = ApprovalLedger()
    ledger.propose({"proposal_id": "PRP-001", "txn_id": "AUR-T101"})
    first = ledger.approve("PRP-001", "sup_vera")
    second = ledger.approve("PRP-001", "sup_vera")
    assert first["executed"] is True
    assert second["executed"] is True
    assert ledger.chain[-1]["event"] == "approve_duplicate_ignored"
    assert ledger.verify_chain() is True
