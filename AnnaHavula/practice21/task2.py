import tempfile
from pathlib import Path

from task1 import Expense, load_csv


def main():
    print("1) статичні методи викликаються без створення обʼєкта")
    for text in ("2026-09-21", "2026-02-30", "2028-02-29", "21.09.2026", "2026-9-1", ""):
        print(f"  Expense.is_valid_date({text!r:<14}) -> {Expense.is_valid_date(text)}")
    print()
    for value in (85.5, "85.50", "85,50", "abc", -5, 0, "nan", True, None):
        print(f"  Expense.is_valid_amount({value!r:<8}) -> {Expense.is_valid_amount(value)}")

    print("\n2) некоректні рядки CSV пропускаються з повідомленням")
    content = (
        "# date;category;amount;comment\n"
        "2026-09-21;food;85.50;lunch\n"
        "2026-02-30;food;10.00;bad date\n"
        "2026-09-22;food;abc;bad amount\n"
        "2026-09-23;food;50.00\n"
        "2026-09-24;;20.00;empty category\n"
        "\n"
        "2026-09-25;transport;32.00;bus\n"
    )
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "test.csv"
        path.write_text(content, encoding="utf-8")
        expenses = load_csv(path)
    print(f"\nloaded: {len(expenses)} of 5 data rows")
    for expense in expenses:
        print("  " + str(expense))


if __name__ == "__main__":
    main()