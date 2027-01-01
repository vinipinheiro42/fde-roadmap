from dag_lab import dag, ingest, unify


def test_dag_has_ordered_tasks():
    assert set(dag.task_ids) == {"ingest", "unify"}
    assert ingest() == "bronze"
    assert unify() == "perfil-a-partir-de-bronze"
