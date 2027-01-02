FROM apache/airflow:3.4.1-python3.12

COPY dbt/requirements.txt /tmp/dbt-requirements.txt

RUN python -m venv /opt/airflow/dbt-venv \
    && /opt/airflow/dbt-venv/bin/python -m pip install --no-cache-dir -r /tmp/dbt-requirements.txt \
    && /opt/airflow/dbt-venv/bin/python -m pip check