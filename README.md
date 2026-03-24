# Data Anomaly Detection Pipeline

End-to-end data project for anomaly detection, quality checks, and reproducible reporting.

## Why this project is strong

- Shows practical data engineering + data science workflow
- Includes schema checks, null/outlier checks, and anomaly modeling
- Provides reproducible outputs for analysis and decision-making
- Includes tests, Docker, and CI

## Features

- Input CSV profiling and quality checks
- Isolation Forest anomaly detection
- Generated output artifacts:
  - `output/quality_report.json`
  - `output/anomalies.csv`

## Run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python src/pipeline.py --input data/sample_transactions.csv --output output
```

## Test

```bash
pytest -q
```
