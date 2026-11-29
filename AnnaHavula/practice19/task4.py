import math
import sys
from datetime import datetime
from pathlib import Path

from task3 import Wallet

OWNER = "Anna Havula"
BUDGET = 3000.00

DATA_FILE = Path(__file__).resolve().parent / "data" / "expenses.csv"


def load_expenses(path):
    expenses = []
    with path.open(encoding="utf-8-sig") as f:
        for number, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                date_s, category, amount_s, comment = [p.strip() for p in line.split(";")]
                date = datetime.strptime(date_s, "%Y-%m-%d").date()
                amount = float(amount_s.replace(",", "."))
                if not math.isfinite(amount) or amount <= 0:
                    raise ValueError("amount must be positive")
            except ValueError as err:
                print(f"warning: line {number} skipped ({err}): {line}", file=sys.stderr)
                continue
            expenses.append((number, date, category, amount, comment))
    return expenses


def main():
    budget = BUDGET
    if len(sys.argv) > 1:
        try:
            budget = float(sys.argv[1].replace(",", "."))
        except ValueError:
            print(f"error: bad budget: {sys.argv[1]!r}", file=sys.stderr)
            sys.exit(2)

    try:
        expenses = load_expenses(DATA_FILE)
        wallet = Wallet(OWNER, budget)
    except OSError as err:
        print(f"error: cannot read {DATA_FILE}: {err}", file=sys.stderr)
        sys.exit(1)
    except ValueError as err:
        print(f"error: {err}", file=sys.stderr)
        sys.exit(1)

    print(f"{wallet.owner}, budget {wallet.balance:.2f}, expenses: {len(expenses)}")

    spent = 0.0
    done = 0
    for number, date, category, amount, comment in expenses:
        try:
            wallet.withdraw(amount)
        except ValueError as err:
            print(f"\nSTOP at line {number}: {date:%d.%m.%Y} {category} "
                  f"{amount:.2f} ({comment})")
            print(f"reason: {err}")
            break
        spent = math.fsum([spent, amount])
        done += 1

    print(f"\nprocessed: {done} of {len(expenses)}")
    print(f"spent:     {spent:.2f}")
    print(f"balance:   {wallet.balance:.2f}")
    print("balance == budget - spent:", wallet.balance == round(budget - spent, 2))
    print("empty wallet:", wallet.is_empty)


if __name__ == "__main__":
    main()