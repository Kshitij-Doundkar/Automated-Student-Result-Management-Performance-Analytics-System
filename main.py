"""Runs the whole project: python main.py"""

import subprocess
import sys
from pathlib import Path

import pandas as pd

from src import analysis, cleaning, report_cards, visuals

ROOT = Path(__file__).parent
RAW = ROOT / "data" / "raw_marks.csv"
OUT = ROOT / "outputs"


def main():
    OUT.mkdir(exist_ok=True)
    if not RAW.exists():
        subprocess.run([sys.executable, str(ROOT / "data" / "generate_data.py")], check=True)

    raw = pd.read_csv(RAW, dtype=str, keep_default_na=False)
    clean, rejects, summary = cleaning.clean_dataframe(raw)
    print("\n== DATA QUALITY ==")
    for k, v in summary.items():
        print(f"  {k:<26}{v}")

    res = analysis.build_results(clean)
    stats, overall = analysis.class_statistics(res)
    print("\n== CLASS OVERVIEW ==")
    for k, v in overall.items():
        print(f"  {k:<26}{v}")
    print("\n== SUBJECT STATISTICS ==")
    print(stats.to_string())
    print("\n== TOP 5 STUDENTS ==")
    print(analysis.toppers(res).to_string(index=False))
    print("\n== AT-RISK STUDENTS (first 8) ==")
    print(res.loc[res["at_risk"], ["roll_no", "name", "percentage", "risk_reasons"]]
          .head(8).to_string(index=False))

    res.to_csv(OUT / "cleaned_results.csv", index=False)
    rejects.to_csv(OUT / "rejected_rows.csv", index=False)
    res[res["at_risk"]].to_csv(OUT / "at_risk_students.csv", index=False)
    stats.to_csv(OUT / "subject_statistics.csv")
    visuals.score_histogram(res, OUT)
    visuals.subject_performance(stats, OUT)
    visuals.grade_chart(analysis.grade_distribution(res), OUT)
    n = report_cards.write_report_cards(res, OUT)
    print(f"\nSaved 3 charts, 4 CSV files and {n} report cards to outputs/")


if __name__ == "__main__":
    main()
