"""Individual report card text files."""
from pathlib import Path

from .grading import CREDITS, SUBJECTS


def write_report_cards(res, out_dir):
    folder = Path(out_dir) / "report_cards"
    folder.mkdir(parents=True, exist_ok=True)
    for _, r in res.iterrows():
        lines = ["=" * 46, "          STUDENT REPORT CARD", "=" * 46,
                 f"Roll No : {r['roll_no']}", f"Name    : {r['name']}", "-" * 46,
                 f"{'Subject':<14}{'Credits':>8}{'Marks':>8}{'Grade':>8}", "-" * 46]
        for s in SUBJECTS:
            mark = "AB" if r[s] != r[s] else f"{r[s]:.0f}"
            lines.append(f"{s:<14}{CREDITS[s]:>8}{mark:>8}{r[s + '_grade']:>8}")
        lines += ["-" * 46, f"Total      : {r['total']:.0f} / {100 * len(SUBJECTS)}",
                  f"Percentage : {r['percentage']}%", f"CGPA       : {r['CGPA']}",
                  f"Result     : {r['result']}"]
        if r["at_risk"]:
            lines.append(f"AT RISK    : {r['risk_reasons']}")
        lines.append("=" * 46)
        (folder / f"{r['roll_no']}.txt").write_text("\n".join(lines), encoding="utf-8")
    return len(res)
