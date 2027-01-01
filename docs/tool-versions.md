# Tool versions

Single reference for every tool and version used in this project.
Python packages are locked per environment (one lock file per place the code runs); this page lists where each lock lives.

Last updated: 2027-01-01 (Stage 0)

## Local machine (Windows 11)

| Tool | Version | Notes |
|---|---|---|
| Python | 3.12.10 | Same minor version as Databricks serverless, the Airflow image default and AWS Lambda |
| Git | 2.45.2 | |
| GitHub CLI | 2.108.0 | |
| OpenTofu | 1.13.14 | Pinned in code with `required_version` |
| AWS CLI | 2.44.11 | Signs in with `aws login` (temporary credentials, no access keys) |
| Docker Desktop | 4.103.0 | Engine 29.10.2, Compose v5.8.1, WSL 2 backend |
| WSL | 3.0.5 | |
| PowerShell | 5.1 | |
| Power BI Desktop | 2.161.851.0 | 64-bit, December 2026 release |

## Python environments

| Environment | Lock file | Status |
|---|---|---|
| Laptop dev venv | `requirements-dev.txt` (from `requirements-dev.in`) | Active since Stage 0 |
| dbt (dbt-core 1.12.8, dbt-databricks 1.13.2) | `dbt/requirements.txt` (from `dbt/requirements.in`) | Active since Stage 0; installed in the laptop dev venv |
| Lambda downloader | Added in its own folder when Stage 1C starts | Planned |
| Airflow image | Added in its own folder when Stage 1D starts | Planned |
| Streaming producer and consumers | Added in its own folder when Phase 2 starts | Planned |

Locks are generated with pip-tools 7.7.0: `pip-compile --strip-extras <file>.in`.
The laptop venv always installs both files together: `pip-sync requirements-dev.txt dbt/requirements.txt`.

## Update rule

Change this page in the same commit as any version change or new lock file.