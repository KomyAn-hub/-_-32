import sys
from datetime import date

from task3 import Expense, build_expenses, total_monthly


class YearlyExpense(Expense):

    def monthly_cost(self):
        return self.amount / 12


YEARLY = [
    (date(2026, 9, 1), "software", 1200.00),
]


def main():
    try:
        expenses = build_expenses()
    except OSError as err:
        print(f"error: cannot read data file: {err}", file=sys.stderr)
        sys.exit(1)

    before = total_monthly(expenses)
    print(f"before: {len(expenses)} expenses, total {before:.2f}")

    for item in YEARLY:
        yearly = YearlyExpense(*item)
        expenses.append(yearly)
        print(f"added:  {type(yearly).__name__} {yearly.describe()} "
              f"-> {yearly.monthly_cost():.2f} per month")

    after = total_monthly(expenses)  # той самий цикл, без змін
    print(f"after:  {len(expenses)} expenses, total {after:.2f}")
    print(f"difference: {after - before:.2f}")


if __name__ == "__main__":
    main()