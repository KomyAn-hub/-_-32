import math
import sys
from datetime import datetime
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"
CSV_FILE = DATA_DIR / "expenses.csv"
JSON_FILE = DATA_DIR / "expenses.json"


class Expense:
    currency = "UAH"
    count = 0

    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment
        Expense.count += 1

    @staticmethod
    def is_valid_date(text):
        if not isinstance(text, str) or len(text) != 10:
            return False
        try:
            datetime.strptime(text, "%Y-%m-%d")
        except ValueError:
            return False
        return True

    @staticmethod
    def _to_float(value):
        if isinstance(value, bool):
            raise TypeError("bool is not an amount")
        if isinstance(value, str):
            value = value.strip().replace(",", ".")
        return float(value)

    @staticmethod
    def is_valid_amount(value):
        try:
            number = Expense._to_float(value)
        except (TypeError, ValueError):
            return False
        return math.isfinite(number) and number > 0

    @classmethod
    def from_csv_line(cls, line):
        parts = [part.strip() for part in line.strip().split(";")]
        if len(parts) != 4:
            raise ValueError(f"expected 4 fields, got {len(parts)}")
        date, category, amount, comment = parts
        if not cls.is_valid_date(date):
            raise ValueError(f"bad date {date!r}")
        if not category:
            raise ValueError("empty category")
        if not cls.is_valid_amount(amount):
            raise ValueError(f"bad amount {amount!r}")
        return cls(date, category, cls._to_float(amount), comment)

    @classmethod
    def from_dict(cls, data):
        try:
            date, category, amount = data["date"], data["category"], data["amount"]
        except (KeyError, TypeError):
            raise ValueError("record must have date, category and amount") from None
        if not cls.is_valid_date(date):
            raise ValueError(f"bad date {date!r}")
        if not isinstance(category, str) or not category.strip():
            raise ValueError("empty category")
        if not cls.is_valid_amount(amount):
            raise ValueError(f"bad amount {amount!r}")
        return cls(date, category.strip(), cls._to_float(amount),
                   str(data.get("comment", "")))

    @classmethod
    def from_input(cls, ask=input):
        while True:
            date = ask("date (YYYY-MM-DD): ").strip()
            if cls.is_valid_date(date):
                break
            print("  bad date, try again")
        while True:
            category = ask("category: ").strip()
            if category:
                break
            print("  category can not be empty")
        while True:
            amount = ask("amount: ").strip()
            if cls.is_valid_amount(amount):
                break
            print("  amount must be a number greater than zero")
        comment = ask("comment: ").strip()
        return cls(date, category, cls._to_float(amount), comment)

    @classmethod
    def set_currency(cls, code):
        if not isinstance(code, str) or len(code) != 3 or not code.isalpha() \
                or not code.isupper():
            raise ValueError(f"currency code must be 3 capital letters: {code!r}")
        cls.currency = code

    def __str__(self):
        text = f"{self.date} {self.category} {self.amount:.2f} {self.currency}"
        return f"{text} ({self.comment})" if self.comment else text

    def __eq__(self, other):
        if not isinstance(other, Expense):
            return NotImplemented
        return ((self.date, self.category, self.amount, self.comment)
                == (other.date, other.category, other.amount, other.comment))

    __hash__ = None


def load_csv(path):
    expenses = []
    with path.open(encoding="utf-8-sig") as f:
        for number, line in enumerate(f, 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            try:
                expenses.append(Expense.from_csv_line(line))
            except ValueError as err:
                print(f"warning: {path.name} line {number} skipped ({err}): "
                      f"{line.strip()}", file=sys.stderr)
    return expenses


def load_json(path):
    with path.open(encoding="utf-8") as f:
        records = json.load(f)
    if not isinstance(records, list):
        raise ValueError("JSON file must contain a list of records")
    expenses = []
    for number, record in enumerate(records, 1):
        try:
            expenses.append(Expense.from_dict(record))
        except ValueError as err:
            print(f"warning: {path.name} record {number} skipped ({err}): {record}",
                  file=sys.stderr)
    return expenses


def main():
    example = Expense.from_csv_line("2026-09-21;food;85.50;lunch")
    print(example.category, example.amount)
    print()

    try:
        from_csv = load_csv(CSV_FILE)
        from_json = load_json(JSON_FILE)
    except (OSError, ValueError) as err:
        print(f"error: {err}", file=sys.stderr)
        sys.exit(1)

    print(f"from CSV:  {len(from_csv)} objects")
    print(f"from JSON: {len(from_json)} objects")
    print("same count:", len(from_csv) == len(from_json))
    print("same data: ", from_csv == from_json)
    print()
    print("first from CSV: ", from_csv[0])
    print("first from JSON:", from_json[0])

    if "--input" in sys.argv:
        print()
        print("new expense from keyboard:")
        try:
            print("created:", Expense.from_input())
        except EOFError:
            print("\ninput was interrupted", file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    main()