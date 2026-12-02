from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-dbt',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:5b8d83d98cc24f758f5291852e6935cad8d4ab6b'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/kraken-macario-chevalier/kraken-sample-dbt:5b8d83d98cc24f758f5291852e6935cad8d4ab6b',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
