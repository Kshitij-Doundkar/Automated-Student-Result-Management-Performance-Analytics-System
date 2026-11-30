"""Creates data/raw_marks.csv: synthetic but deliberately messy student marks."""
import csv
import random
from pathlib import Path

random.seed(42)
SUBJECTS = ["Python", "DBMS", "Mathematics", "Networks", "Statistics"]
FIRST = ["Aarav", "Diya", "Rohan", "Sneha", "Kabir", "Isha", "Vikram", "Meera",
         "Arjun", "Pooja", "Nikhil", "Riya", "Karan", "Anita", "Sahil", "Neha"]
LAST = ["Patil", "Deshmukh", "Joshi", "Kulkarni", "Shinde", "More", "Pawar", "Jadhav"]


def messy_mobile():
    base = random.choice("6789") + "".join(random.choices("0123456789", k=9))
    r = random.random()
    if r < 0.60:
        return base
    if r < 0.75:
        return "+91 " + base
    if r < 0.85:
        return base[:5] + "-" + base[5:]
    if r < 0.93:
        return base[:-1]          # invalid: 9 digits
    return "12345"                # invalid


def messy_mark(ability):
    m = int(min(100, max(0, random.gauss(ability, 14))))
    r = random.random()
    if r < 0.02:
        return "AB"
    if r < 0.06:
        return f"{m}*"
    if r < 0.07:
        return ""
    if r < 0.10:
        return f" {m} "
    return str(m)


def main():
    rows = []
    for i in range(1, 121):
        ability = random.gauss(35, 5) if random.random() < 0.10 else random.gauss(70, 11)
        name = f"{random.choice(FIRST)} {random.choice(LAST)}"
        roll = f"PG24CS{i:03d}"
        r = random.random()
        if r < 0.04:
            roll = roll.lower().replace("cs0", "cs 0")   # fixable
        elif r < 0.07:
            roll = f"PG24CS{i}"                           # invalid
        email = f"{name.split()[0].lower()}{i}@college.edu"
        if random.random() < 0.05:
            email = email.replace("@", "#")
        rows.append([roll, name, email, messy_mobile()] + [messy_mark(ability) for _ in SUBJECTS])
    rows += random.sample(rows, 4)                        # duplicates
    random.shuffle(rows)
    out = Path(__file__).parent / "raw_marks.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["roll_no", "name", "email", "mobile"] + SUBJECTS)
        w.writerows(rows)
    print(f"Generated {len(rows)} raw rows -> {out}")


if __name__ == "__main__":
    main()
