"""NumPy / Pandas analysis: grades, CGPA, class statistics, at-risk flags."""
import numpy as np
import pandas as pd

from .grading import (CREDITS, PASS_MARK, SUBJECTS, grade_letter, grade_point,
                      risk_reasons)


def build_results(df):
    out = df.copy()
    for s in SUBJECTS:
        out[f"{s}_grade"] = out[s].map(grade_letter)

    gp = np.array([[grade_point(v) for v in row] for row in out[SUBJECTS].to_numpy()])
    credits = np.array([CREDITS[s] for s in SUBJECTS])
    out["CGPA"] = np.round(gp @ credits / credits.sum(), 2)

    marks = out[SUBJECTS].fillna(0).to_numpy()
    out["total"] = marks.sum(axis=1)
    out["percentage"] = np.round(marks.mean(axis=1), 2)
    all_pass = (out[SUBJECTS].fillna(0) >= PASS_MARK).all(axis=1)
    out["result"] = np.where(all_pass, "PASS", "FAIL")

    reasons = [risk_reasons(dict(zip(SUBJECTS, r)), p)
               for r, p in zip(out[SUBJECTS].to_numpy(), out["percentage"])]
    out["at_risk"] = [bool(r) for r in reasons]
    out["risk_reasons"] = ["; ".join(r) for r in reasons]
    return out


def class_statistics(res):
    marks = res[SUBJECTS]
    arr = marks.to_numpy()
    stats = pd.DataFrame({
        "average": np.round(np.nanmean(arr, axis=0), 2),
        "std_dev": np.round(np.nanstd(arr, axis=0), 2),
        "highest": np.nanmax(arr, axis=0),
        "lowest": np.nanmin(arr, axis=0),
        "pass_percent": np.round((marks.fillna(0) >= PASS_MARK).mean().to_numpy() * 100, 1),
    }, index=SUBJECTS)
    overall = {
        "students": len(res),
        "overall_pass_percent": round(float((res["result"] == "PASS").mean() * 100), 1),
        "class_average_percentage": round(float(res["percentage"].mean()), 2),
        "median_cgpa": float(np.median(res["CGPA"])),
        "at_risk_count": int(res["at_risk"].sum()),
    }
    return stats, overall


def toppers(res, n=5):
    cols = ["roll_no", "name", "CGPA", "percentage"]
    return res.sort_values(["CGPA", "percentage"], ascending=False).head(n)[cols]


def grade_distribution(res):
    order = ["O", "A+", "A", "B+", "B", "C", "F", "AB"]
    counts = pd.concat([res[f"{s}_grade"] for s in SUBJECTS]).value_counts()
    return counts.reindex(order, fill_value=0)
