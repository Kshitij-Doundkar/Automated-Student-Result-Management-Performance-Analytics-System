# Automated Student Result Management & Performance Analytics System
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
![Score distribution](Graphs/score_distribution.png)
![Subject performance](Graphs/subject_performance.png)
![Grades](Graphs/grade_distribution.png)

## Screenshots
<img width="992" height="1017" alt="Screenshot 2026-11-30 163936" src="https://github.com/user-attachments/assets/b515c7bc-491f-4a1c-9197-ef0366202ac5" />


## Resume bullet
Built an automated student result analytics system that processes exam data for 100+ records
using Pandas/NumPy, auto-generates report cards, and visualizes class performance trends to
support academic decision-making.
