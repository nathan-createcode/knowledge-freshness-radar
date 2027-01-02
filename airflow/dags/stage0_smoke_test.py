import platform
from datetime import UTC, datetime

import pendulum
from airflow.sdk import dag, task

DAG_ID = "stage0_smoke_test"
START_DATE = pendulum.datetime(2027, 1, 1, tz="UTC")
EXPECTED_PYTHON = "3.12"


@task
def report_environment():
    python_version = platform.python_version()
    utc_time = datetime.now(UTC).isoformat()
    print(f"Python version: {python_version}")
    print(f"UTC time: {utc_time}")
    return {"python_version": python_version, "utc_time": utc_time}


@task
def check_environment(environment):
    python_version = environment["python_version"]
    if not python_version.startswith(EXPECTED_PYTHON):
        raise ValueError(
            f"Python version {python_version} does not match {EXPECTED_PYTHON}"
        )
    print("Environment OK")


@dag(
    dag_id=DAG_ID,
    start_date=START_DATE,
    schedule=None,
    catchup=False,
)
def stage0_smoke_test():
    environment = report_environment()
    check_environment(environment)


stage0_smoke_test()