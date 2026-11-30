"""Grading rules: conditional grade logic, CGPA and at-risk rules."""
import math

SUBJECTS = ["Python", "DBMS", "Mathematics", "Networks", "Statistics"]
CREDITS = {"Python": 4, "DBMS": 4, "Mathematics": 3, "Networks": 3, "Statistics": 2}
PASS_MARK = 40
AT_RISK_PERCENT = 50

# (minimum marks, letter, grade point)
BANDS = [(90, "O", 10), (80, "A+", 9), (70, "A", 8), (60, "B+", 7),
         (50, "B", 6), (40, "C", 5)]


def is_missing(marks):
    return marks is None or (isinstance(marks, float) and math.isnan(marks))


def grade_letter(marks):
    if is_missing(marks):
        return "AB"
    for low, letter, _ in BANDS:
        if marks >= low:
            return letter
    return "F"


def grade_point(marks):
    if is_missing(marks):
        return 0
    for low, _, gp in BANDS:
        if marks >= low:
            return gp
    return 0


def risk_reasons(row_marks, percentage):
    """Return a list of reasons a student is at risk (empty list = safe)."""
    reasons = []
    failed = [s for s, m in row_marks.items() if not is_missing(m) and m < PASS_MARK]
    absent = [s for s, m in row_marks.items() if is_missing(m)]
    if failed:
        reasons.append("Failed: " + ", ".join(failed))
    if absent:
        reasons.append("Absent/missing: " + ", ".join(absent))
    if percentage < AT_RISK_PERCENT:
        reasons.append(f"Overall below {AT_RISK_PERCENT}%")
    return reasons
