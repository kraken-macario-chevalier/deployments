from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='job-dbt',
    schedule='15 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 1, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:991c7063d77900657d6711bd2b9d62ceae695230'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/kraken-macario-chevalier/job-dbt:991c7063d77900657d6711bd2b9d62ceae695230',
        execution_timeout=timedelta(minutes=20),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
