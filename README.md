# Automated Student Result Management & Performance Analytics System

**Group:** G11 · **Project:** P2 · **Members:** FM1111, FM1214

## Problem statement
Colleges receive bulk marks files full of inconsistent entries. This system ingests the
raw CSV, validates it, computes grades and CGPA, flags at-risk students, prints class-wide
insights and writes one report card per student.

## Dataset
`data/generate_data.py` creates `data/raw_marks.csv` (120 students, 5 subjects) with mixed
problems: `AB` and `78*` marks, blank marks, padded spaces, lowercase or malformed roll numbers,
bad emails, mobiles with `+91` or dashes, and duplicate rows. `main.py` runs it automatically.

## How to run
```bash
pip install -r requirements.txt
python main.py
```

## Structure
| File | Role |
|---|---|
| `src/grading.py` | Grade bands, credits, CGPA points, at-risk rules |
| `src/cleaning.py` | Regex validation and cleaning |
| `src/analysis.py` | Pandas/NumPy statistics, toppers, grade distribution |
| `src/visuals.py` | Matplotlib charts |
| `src/report_cards.py` | Per-student text report cards |

## Regex patterns
1. Roll number `^PG\d{2}[A-Z]{2}\d{3}$` (after stripping spaces and upper-casing)
2. Email `^[\w.+-]+@[\w-]+(\.[\w-]+)+$`
3. Mobile `^[6-9]\d{9}$` after removing `+91`, spaces and dashes
4. Marks `^\s*(\d{1,3}(?:\.\d+)?)\s*\*?\s*$` and `AB`

## Charts
![Score distribution](outputs/score_distribution.png)
![Subject performance](outputs/subject_performance.png)
![Grades](outputs/grade_distribution.png)

## Screenshots
Add at least two terminal screenshots to `screenshots/` and link them here.

## Resume bullet
Built an automated student result analytics system that processes exam data for 100+ records
using Pandas/NumPy, auto-generates report cards, and visualizes class performance trends to
support academic decision-making.
