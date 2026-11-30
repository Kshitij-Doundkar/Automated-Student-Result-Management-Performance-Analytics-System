"""Regex based validation and cleaning of the raw marks file."""
import re

import numpy as np
import pandas as pd

from .grading import SUBJECTS

ROLL_RE = re.compile(r"^PG\d{2}[A-Z]{2}\d{3}$")
EMAIL_RE = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")
MOBILE_RE = re.compile(r"^[6-9]\d{9}$")
MARK_RE = re.compile(r"^\s*(\d{1,3}(?:\.\d+)?)\s*\*?\s*$")
ABSENT_RE = re.compile(r"^\s*AB\s*$", re.IGNORECASE)


def normalise_roll(value):
    return re.sub(r"\s+", "", str(value)).upper()


def normalise_mobile(value):
    digits = re.sub(r"[\s\-]", "", str(value))
    return re.sub(r"^(?:\+91|91|0)(?=\d{10}$)", "", digits)


def clean_mark(value):
    """'78*' -> 78.0, 'AB' / blank / junk / >100 -> NaN."""
    text = "" if pd.isna(value) else str(value)
    if ABSENT_RE.match(text):
        return np.nan
    m = MARK_RE.match(text)
    if not m:
        return np.nan
    mark = float(m.group(1))
    return mark if 0 <= mark <= 100 else np.nan


def clean_dataframe(raw):
    """Return (clean_df, rejects_df, summary_dict)."""
    df = raw.copy()
    summary = {"raw_rows": len(df)}

    df["roll_no"] = df["roll_no"].map(normalise_roll)
    bad_roll = ~df["roll_no"].str.match(ROLL_RE)
    rejects = df[bad_roll].copy()
    rejects["reason"] = "Invalid roll number"
    df = df[~bad_roll]
    summary["invalid_roll_rejected"] = int(bad_roll.sum())

    before = len(df)
    df = df.drop_duplicates(subset="roll_no", keep="first")
    summary["duplicates_removed"] = before - len(df)

    df["mobile"] = df["mobile"].map(normalise_mobile)
    df["valid_mobile"] = df["mobile"].str.match(MOBILE_RE)
    df["valid_email"] = df["email"].astype(str).str.match(EMAIL_RE)
    summary["invalid_mobile"] = int((~df["valid_mobile"]).sum())
    summary["invalid_email"] = int((~df["valid_email"]).sum())

    star = df[SUBJECTS].apply(lambda c: c.astype(str).str.contains(r"\*"))
    summary["star_marks_cleaned"] = int(star.to_numpy().sum())
    for s in SUBJECTS:
        df[s] = df[s].map(clean_mark)
    summary["absent_or_missing_marks"] = int(df[SUBJECTS].isna().to_numpy().sum())

    df["name"] = df["name"].str.strip().str.title()
    return df.reset_index(drop=True), rejects, summary
