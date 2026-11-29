import sys

from task1 import CSV_FILE, Expense, load_csv


def show(title, expenses, n=3):
    print(title)
    for expense in expenses[:n]:
        print("  " + str(expense))


def main():
    try:
        expenses = load_csv(CSV_FILE)
    except OSError as err:
        print(f"error: cannot read {CSV_FILE}: {err}", file=sys.stderr)
        sys.exit(1)

    print(f"objects created: {Expense.count}")
    print(f"Expense.currency = {Expense.currency}")
    show("before:", expenses)

    Expense.set_currency("USD")
    print(f"\nafter Expense.set_currency('USD'): Expense.currency = {Expense.currency}")
    show("after:", expenses)
    print("all objects show USD:", all(e.currency == "USD" for e in expenses))
    print("a new object also:   ", Expense("2026-10-01", "food", 10.0, "new"))

    print()
    try:
        Expense.set_currency("dollars")
    except ValueError as err:
        print("ValueError:", err)
    print(f"objects created in total: {Expense.count}")


if __name__ == "__main__":
    main()