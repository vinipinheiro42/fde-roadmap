"""DAG Airflow de laboratorio. As tarefas sao funcoes Python chamadas pelo teste.

O scheduler web nao sobe no CI. O DAG e importavel e as tarefas executam em sequencia.
"""

from __future__ import annotations

from datetime import datetime

from airflow import DAG
from airflow.operators.python import PythonOperator


def ingest() -> str:
    return "bronze"


def unify(ti=None) -> str:
    previous = ti.xcom_pull(task_ids="ingest") if ti is not None else "bronze"
    return f"perfil-a-partir-de-{previous}"


with DAG(
    dag_id="prj010_perfil",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
) as dag:
    ingest_task = PythonOperator(task_id="ingest", python_callable=ingest)
    unify_task = PythonOperator(task_id="unify", python_callable=unify)
    ingest_task >> unify_task
