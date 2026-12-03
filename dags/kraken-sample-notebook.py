from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-notebook',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:4c229579747445c064037423aab23ef89ed211fb'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/kraken-macario-chevalier/kraken-sample-notebook:4c229579747445c064037423aab23ef89ed211fb',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
