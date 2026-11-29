import sys
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "expenses.csv"
LIMIT = 100

class Expense:
    def __init__(self, date, category, amount, comment):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment

    @classmethod
    def from_line(cls, line):
        parts = [part.strip() for part in line.split(";")]
        if len(parts) != 4:
            raise ValueError(f"expected 4 fields, got {len(parts)}")
        date = datetime.strptime(parts[0], "%Y-%m-%d").date()
        amount = float(parts[2].replace(",", "."))
        return cls(date, parts[1], amount, parts[3])

    def is_big(self, limit):
        return self.amount > limit

    def describe(self):
        return f"{self.date:%d.%m.%Y} {self.category} {self.amount:.2f} ({self.comment})"


def data_lines(path):
    with path.open(encoding="utf-8-sig") as f:
        for number, line in enumerate(f, 1):
            line = line.strip()
            if line and not line.startswith("#"):
                yield number, line


def load_expenses(path):
    expenses = []
    for number, line in data_lines(path):
        try:
            expenses.append(Expense.from_line(line))
        except ValueError as err:
            print(f"warning: line {number} skipped ({err}): {line}", file=sys.stderr)
    return expenses


def main():
    try:
        expenses = load_expenses(DATA_FILE)
        rows = sum(1 for _ in data_lines(DATA_FILE))
    except OSError as err:
        print(f"error: cannot read {DATA_FILE}: {err}", file=sys.stderr)
        sys.exit(1)

    print(f"objects: {len(expenses)}, data rows in file: {rows}, equal: {len(expenses) == rows}")
    print(f"big expenses (> {LIMIT}):")
    for expense in expenses:
        if expense.is_big(LIMIT):
            print("  " + expense.describe())


if __name__ == "__main__":
    main()