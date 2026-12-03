from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-python',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:c339a752aa21a740c2fa30b9be67746a9472a1cf'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/kraken-macario-chevalier/kraken-sample-python:c339a752aa21a740c2fa30b9be67746a9472a1cf',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
