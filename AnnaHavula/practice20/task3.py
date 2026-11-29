import math
import sys
from datetime import date, datetime
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "expenses.csv"


class Expense:

    def __init__(self, date, category, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) \
                or not math.isfinite(amount) or amount < 0:
            raise ValueError(f"amount must be a non-negative number: {amount!r}")
        self.date = date
        self.category = category
        self.amount = amount

    def monthly_cost(self):
        return self.amount

    def describe(self):
        return f"{self.date:%d.%m.%Y} {self.category} {self.amount:.2f}"


class RecurringExpense(Expense):

    def __init__(self, date, category, amount, times_per_month):
        super().__init__(date, category, amount)
        if not isinstance(times_per_month, int) or times_per_month < 1:
            raise ValueError("times_per_month must be a positive integer")
        self.times_per_month = times_per_month

    def monthly_cost(self):
        return self.amount * self.times_per_month


class SharedExpense(Expense):

    def __init__(self, date, category, amount, people):
        super().__init__(date, category, amount)
        if not isinstance(people, int) or people < 1:
            raise ValueError("people must be a positive integer")
        self.people = people

    def monthly_cost(self):
        return self.amount / self.people


RECURRING = [
    (date(2026, 9, 1), "transport", 15.00, 40),
    (date(2026, 9, 1), "communication", 250.00, 1),
]
SHARED = [
    (date(2026, 9, 1), "rent", 12000.00, 3),
    (date(2026, 9, 1), "internet", 300.00, 2),
]


def load_plain_expenses(path):
    expenses = []
    with path.open(encoding="utf-8-sig") as f:
        for number, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                date_s, category, amount_s, _ = [p.strip() for p in line.split(";")]
                expenses.append(Expense(datetime.strptime(date_s, "%Y-%m-%d").date(),
                                        category, float(amount_s.replace(",", "."))))
            except ValueError as err:
                print(f"warning: line {number} skipped ({err}): {line}", file=sys.stderr)
    return expenses


def build_expenses():
    expenses = load_plain_expenses(DATA_FILE)
    expenses += [RecurringExpense(*item) for item in RECURRING]
    expenses += [SharedExpense(*item) for item in SHARED]
    return expenses


def total_monthly(expenses):
    total = 0.0
    for expense in expenses:
        total += expense.monthly_cost()
    return round(total, 2)


def main():
    try:
        expenses = build_expenses()
    except OSError as err:
        print(f"error: cannot read {DATA_FILE}: {err}", file=sys.stderr)
        sys.exit(1)

    print("special expenses:")
    for expense in expenses:
        if type(expense) is not Expense:
            print(f"  {type(expense).__name__:<17}{expense.describe():<36}"
                  f"-> {expense.monthly_cost():>9.2f} per month")

    plain = [e for e in expenses if type(e) is Expense]
    print(f"\nplain expenses from file: {len(plain)}, "
          f"their sum: {total_monthly(plain):.2f}")
    print(f"total monthly cost of {len(expenses)} expenses: "
          f"{total_monthly(expenses):.2f}")


if __name__ == "__main__":
    main()