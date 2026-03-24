from pathlib import Path

from src.pipeline import run_pipeline


def test_pipeline_outputs_files(tmp_path: Path) -> None:
    input_csv = "data/sample_transactions.csv"
    report_path, anomalies_path = run_pipeline(input_csv, str(tmp_path))
    assert report_path.exists()
    assert anomalies_path.exists()
