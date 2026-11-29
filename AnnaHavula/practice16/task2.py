"""Лабораторна 36, завдання 2. Прочитати -> змінити -> записати."""
import hashlib
import json
import sys
from datetime import date
from pathlib import Path

NAME = "Anna"
SURNAME = "Havula"
GROUP = "IT-32"

NEW_RECORD = {"category": "food", "amount": 45.00, "comment": "added by task2"}

MIN_AMOUNT = 10

SCRIPT_DIR = Path(__file__).resolve().parent
SOURCE = SCRIPT_DIR / "data" / "expenses.json"
TARGET = SCRIPT_DIR / "data" / "expenses_updated.json"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    print(f"{NAME} {SURNAME}, {GROUP}")

    try:
        before = digest(SOURCE)
        with SOURCE.open(encoding="utf-8") as f:
            records = json.load(f)
    except OSError as err:
        print(f"error: cannot read {SOURCE.name}: {err}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as err:
        print(f"error: {SOURCE.name} is broken at line {err.lineno}, "
              f"column {err.colno}: {err.msg}", file=sys.stderr)
        sys.exit(1)
    if not isinstance(records, list):
        print(f"error: {SOURCE.name} must contain a list", file=sys.stderr)
        sys.exit(1)

    original_count = len(records)

    new_record = {"date": date.today().isoformat(), **NEW_RECORD}
    records.append(new_record)

    kept = [r for r in records if r["amount"] >= MIN_AMOUNT]
    removed = len(records) - len(kept)

    try:
        with TARGET.open("w", encoding="utf-8") as f:
            json.dump(kept, f, indent=2, ensure_ascii=False)
            f.write("\n")
    except OSError as err:
        print(f"error: cannot write {TARGET.name}: {err}", file=sys.stderr)
        sys.exit(1)

    print(f"read:    {original_count} records from {SOURCE.name}")
    print(f"added:   1 ({new_record['date']} {new_record['category']} "
          f"{new_record['amount']:.2f})")
    print(f"removed: {removed} (amount < {MIN_AMOUNT})")
    print(f"saved:   {len(kept)} records to {TARGET.name}")
    print("original file unchanged:", digest(SOURCE) == before)
    print("small records left in new file:", any(r["amount"] < MIN_AMOUNT for r in kept))


if __name__ == "__main__":
    main()