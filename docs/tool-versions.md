# Tool versions

Single reference for every tool and version used in this project.
Python packages are locked per environment (one lock file per place the code runs); this page lists where each lock lives.

Last updated: 2027-01-02 (Stage 0)

## Local machine (Windows 11)

| Tool | Version | Notes |
|---|---|---|
| Python | 3.12.10 | Same minor version as Databricks serverless, AWS Lambda and the pinned Airflow image tag |
| Git | 2.45.2 | |
| GitHub CLI | 2.108.0 | |
| OpenTofu | 1.13.14 | Pinned in code with `required_version` |
| AWS CLI | 2.44.11 | Signs in with `aws login` (temporary credentials, no access keys); separate `floci` profile for the local emulator |
| Docker Desktop | 4.103.0 | Engine 29.10.2, Compose v5.8.1, WSL 2 backend |
| WSL | 3.0.5 | Memory capped at 5 GB, swap 2 GB |
| PowerShell | 5.1 | |
| Power BI Desktop | 2.161.851.0 | 64-bit, December 2026 release |

## Containers (`compose.yaml`)

| Service | Image | Profile | Notes |
|---|---|---|---|
| Airflow | `kfr-airflow:3.4.1-dbt1.12.8` | `batch` | Built from `apache/airflow:3.4.1-python3.12`; LocalExecutor; dbt lives in its own venv inside the image |
| Airflow metadata database | `postgres:16.16-bookworm` | `batch` | Not published to the host |
| Kafka | `apache/kafka:4.3.2` | `stream` | Single broker, 4-day retention |
| Floci | `floci/floci:2.7.0` | `aws-local` | Local AWS emulator; do not use 2.6.0 or older (CVE-2026-156316, CVE-2026-156317) |

## Python environments

| Environment | Lock file | Status |
|---|---|---|
| Laptop dev venv | `requirements-dev.txt` (from `requirements-dev.in`) | Active since Stage 0 |
| dbt (dbt-core 1.12.8, dbt-databricks 1.13.2) | `dbt/requirements.txt` (from `dbt/requirements.in`) | Active since Stage 0; installed in the laptop dev venv and in the Airflow image |
| Lambda downloader | Added in its own folder when Stage 1C starts | Planned |
| Airflow extra packages | Added in its own folder when Stage 1D starts, if needed | Planned |
| Streaming producer and consumers | Added in its own folder when Phase 2 starts | Planned |

Locks are generated with pip-tools 7.7.0: `pip-compile --strip-extras <file>.in`.
The laptop venv always installs both files together: `pip-sync requirements-dev.txt dbt/requirements.txt`.

## Update rule

Change this page in the same commit as any version change or new lock file.