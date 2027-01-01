import sharing


def setup_module():
    sharing.apply_schema()


def test_manager_sees_only_own_portfolio():
    conn = sharing.connect()
    rows = sharing.visible_customers(conn, "mgr_ana")
    ids = {r["customer_id"] for r in rows}
    assert ids == {"AUR-C001", "AUR-C003"}
    assert "cpf" not in rows[0]
    conn.close()


def test_partner_does_not_see_restricted_fields_or_other_customers():
    conn = sharing.connect()
    rows = sharing.visible_customers(conn, "ptr_caio")
    assert [r["customer_id"] for r in rows] == ["AUR-C001"]
    assert "cpf" not in rows[0]
    assert "balance_brl" not in rows[0]
    conn.close()


def test_service_agent_does_not_widen_to_manager_view():
    conn = sharing.connect()
    service_rows = sharing.visible_customers(conn, "mgr_ana", mode="service")
    manager_rows = sharing.visible_customers(conn, "mgr_ana", mode="user_context")
    assert len(service_rows) < len(manager_rows) or {r["customer_id"] for r in service_rows} != {r["customer_id"] for r in manager_rows}
    assert all("email" not in r for r in service_rows)
    conn.close()
