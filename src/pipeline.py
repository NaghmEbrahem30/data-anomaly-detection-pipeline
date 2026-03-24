import argparse
import json
from pathlib import Path

import pandas as pd
from sklearn.ensemble import IsolationForest


def build_quality_report(df: pd.DataFrame) -> dict:
    report = {
        "row_count": int(len(df)),
        "column_count": int(len(df.columns)),
        "null_counts": {c: int(df[c].isna().sum()) for c in df.columns},
    }
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    report["numeric_columns"] = numeric_cols
    report["summary"] = {
        col: {
            "mean": float(df[col].mean()),
            "std": float(df[col].std(ddof=0)),
            "min": float(df[col].min()),
            "max": float(df[col].max()),
        }
        for col in numeric_cols
    }
    return report


def detect_anomalies(df: pd.DataFrame, contamination: float = 0.1) -> pd.DataFrame:
    numeric_df = df.select_dtypes(include=["number"]).copy()
    model = IsolationForest(random_state=42, contamination=contamination)
    preds = model.fit_predict(numeric_df)
    scored = df.copy()
    scored["is_anomaly"] = preds == -1
    return scored


def run_pipeline(input_path: str, output_dir: str) -> tuple[Path, Path]:
    input_file = Path(input_path)
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(input_file)
    report = build_quality_report(df)
    scored = detect_anomalies(df)

    report_path = out_dir / "quality_report.json"
    anomalies_path = out_dir / "anomalies.csv"

    with report_path.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    scored[scored["is_anomaly"]].to_csv(anomalies_path, index=False)
    return report_path, anomalies_path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Input CSV path")
    parser.add_argument("--output", required=True, help="Output directory")
    args = parser.parse_args()
    report_path, anomalies_path = run_pipeline(args.input, args.output)
    print(f"Quality report: {report_path}")
    print(f"Anomalies file: {anomalies_path}")


if __name__ == "__main__":
    main()
