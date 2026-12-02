from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='job-python',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:7d54b9153e1994ef1ae1ec30b9c3e1d71b144ea4'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/kraken-macario-chevalier/job-python:7d54b9153e1994ef1ae1ec30b9c3e1d71b144ea4',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={'SOURCE_URL': 'data/stations.csv'},
    )
