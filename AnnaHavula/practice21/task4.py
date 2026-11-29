import math
import sys
from pathlib import Path

NAME = "Anna"
SURNAME = "Havula"
GROUP = "IT-32"
INCOMES = [
    ("2026-09-05", "stipend", 2000.00),
    ("2026-09-20", "part-time", 600.00),
]
TRANSFERS = [
    ("2026-09-10", "card A", "card B", 500.00),
]

DATA_FILE = Path(__file__).resolve().parent / "data" / "expenses.csv"


class Expense:
    kind = "expenses"

    def __init__(self, date, category, amount):
        self.date, self.category, self.amount = date, category, amount

    @classmethod
    def from_csv_line(cls, line):
        date, category, amount, _ = [p.strip() for p in line.strip().split(";")]
        return cls(date, category, float(amount.replace(",", ".")))

    def balance_change(self):
        return -self.amount


class Income:
    kind = "income"

    def __init__(self, date, source, amount):
        self.date, self.source, self.amount = date, source, amount

    def balance_change(self):
        return self.amount


class Transfer:
    kind = "transfers"

    def __init__(self, date, from_card, to_card, amount):
        self.date, self.from_card, self.to_card, self.amount = date, from_card, to_card, amount

    def balance_change(self):
        return 0


def load_expenses(path):
    expenses = []
    with path.open(encoding="utf-8-sig") as f:
        for number, line in enumerate(f, 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            try:
                expenses.append(Expense.from_csv_line(line))
            except ValueError as err:
                print(f"warning: line {number} skipped ({err}): {line.strip()}",
                      file=sys.stderr)
    return expenses


def main():
    print(f"{NAME} {SURNAME}, {GROUP}")

    try:
        items = load_expenses(DATA_FILE)
    except OSError as err:
        print(f"error: cannot read {DATA_FILE}: {err}", file=sys.stderr)
        sys.exit(1)
    items += [Income(*item) for item in INCOMES]
    items += [Transfer(*item) for item in TRANSFERS]

    parts = {"income": [], "expenses": [], "transfers": []}
    changes = []
    for item in items:
        change = item.balance_change()
        parts[item.kind].append(change)
        changes.append(change)

    for label in ("income", "expenses", "transfers"):
        print(f"{label + ':':<10}{math.fsum(parts[label]):>8.2f}")
    print(f"{'balance:':<10}{math.fsum(changes):>8.2f}")


if __name__ == "__main__":
    main()