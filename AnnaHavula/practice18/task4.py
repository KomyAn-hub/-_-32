import math
import sys

from task3 import DATA_FILE, Expense, load_expenses


class ExpenseBook:
    def __init__(self):
        self.expenses = []

    def add(self, expense):
        if not isinstance(expense, Expense):
            raise TypeError("expected an Expense object")
        self.expenses.append(expense)

    def total(self):
        return round(math.fsum(e.amount for e in self.expenses), 2)

    def categories(self):
        return list(dict.fromkeys(e.category for e in self.expenses))

    def by_category(self, category):
        return round(math.fsum(e.amount for e in self.expenses
                               if e.category == category), 2)

    def top(self, n):
        return sorted(self.expenses, key=lambda e: e.amount, reverse=True)[:n]

    def __len__(self):
        return len(self.expenses)


def control_totals(path):
    totals = {}
    with path.open(encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            _, category, amount, _ = line.split(";")
            totals[category] = totals.get(category, 0.0) + float(amount)
    return {category: round(total, 2) for category, total in totals.items()}


def main():
    book = ExpenseBook()
    try:
        for expense in load_expenses(DATA_FILE):
            book.add(expense)
        control = control_totals(DATA_FILE)
    except OSError as err:
        print(f"error: cannot read {DATA_FILE}: {err}", file=sys.stderr)
        sys.exit(1)

    print(f"records: {len(book)}")
    print(f"total:   {book.total():.2f}")
    print()
    print("by category:")
    for category in book.categories():
        print(f"  {category:<10}{book.by_category(category):>9.2f}")
    print()
    print("top 3:")
    for expense in book.top(3):
        print("  " + expense.describe())
    print()

    by_category = {c: book.by_category(c) for c in book.categories()}
    print("matches independent control sum:",
          by_category == control and book.total() == round(sum(control.values()), 2))


if __name__ == "__main__":
    main()