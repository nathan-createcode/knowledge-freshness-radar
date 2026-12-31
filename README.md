# knowledge-freshness-radar

A data pipeline that helps the data team of a (fictional) AI-assistant company decide which articles in its knowledge sources should be refreshed first, by combining hourly reader traffic with a live stream of edits.

> **Status: work in progress.** Planning is complete and the foundations are being set up. Phase 1 (batch pipeline) is targeted for February 2027; Phase 2 (streaming) follows. Results will be published here only after they are measured.

## Planned stack

Python, SQL, PySpark on Databricks, dbt, Apache Airflow, Apache Kafka, AWS (S3, Lambda, Athena, Glue Data Catalog), Terraform (OpenTofu), Floci, Docker Compose, GitHub Actions, Power BI.

## Data source

This project uses public Wikimedia analytics data (pageviews and MediaWiki history, released under CC0) and the Wikimedia EventStreams service. It is not affiliated with or endorsed by the Wikimedia Foundation. No data is stored in this repository: the pipeline is published, not the data.

## License

The code in this repository is released under the MIT License. This is a non-commercial portfolio project.