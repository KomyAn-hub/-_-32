import json
import re
import sys
from datetime import date, datetime
from pathlib import Path

NAME = "Anna"
SURNAME = "Havula"
GROUP = "IT-32"

SCRIPT_DIR = Path(__file__).resolve().parent
CSV_FILE = SCRIPT_DIR / "data" / "expenses.csv"
FILE_DEFAULT = SCRIPT_DIR / "data" / "dates_default.json"
FILE_MANUAL = SCRIPT_DIR / "data" / "dates_manual.json"

ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def load_expenses(path):
    expenses = []
    with path.open(encoding="utf-8-sig") as f:
        for number, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                day, category, amount, _ = [p.strip() for p in line.split(";")]
                expenses.append({"date": datetime.strptime(day, "%Y-%m-%d").date(),
                                 "category": category,
                                 "amount": float(amount.replace(",", "."))})
            except ValueError as err:
                print(f"warning: line {number} skipped ({err}): {line}", file=sys.stderr)
    return expenses


def is_iso_date(value):
    if not isinstance(value, str) or not ISO_DATE.fullmatch(value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def date_default(obj):
    if isinstance(obj, date):
        return obj.isoformat()
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")


def dates_hook(record):
    return {key: date.fromisoformat(value) if is_iso_date(value) else value
            for key, value in record.items()}


def dates_to_strings(obj):
    if isinstance(obj, date):
        return obj.isoformat()
    if isinstance(obj, dict):
        return {key: dates_to_strings(value) for key, value in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [dates_to_strings(item) for item in obj]
    return obj


def strings_to_dates(obj):
    if is_iso_date(obj):
        return date.fromisoformat(obj)
    if isinstance(obj, dict):
        return {key: strings_to_dates(value) for key, value in obj.items()}
    if isinstance(obj, list):
        return [strings_to_dates(item) for item in obj]
    return obj


def all_dates(data):
    return (isinstance(data["report_date"], date)
            and all(isinstance(e["date"], date) for e in data["expenses"]))


def main():
    print(f"{NAME} {SURNAME}, {GROUP}")

    try:
        expenses = load_expenses(CSV_FILE)
    except OSError as err:
        print(f"error: cannot read {CSV_FILE.name}: {err}", file=sys.stderr)
        sys.exit(1)

    original = {"owner": f"{NAME} {SURNAME}", "report_date": date(2026, 11, 1),
                "expenses": expenses}
    print(f"data: report_date={original['report_date']!r}, "
          f"{len(expenses)} expenses with date objects")

    print("\n1) json.dumps із обʼєктом date")
    try:
        json.dumps(original)
    except TypeError as err:
        print("TypeError:", err)

    print("\n2) спосіб 1: default= (запис) і object_hook= (читання)")
    with FILE_DEFAULT.open("w", encoding="utf-8") as f:
        json.dump(original, f, indent=2, ensure_ascii=False, default=date_default)
    text = FILE_DEFAULT.read_text(encoding="utf-8")
    print(f"saved: {FILE_DEFAULT.relative_to(SCRIPT_DIR).as_posix()}, "
          f"report_date in file: {json.loads(text)['report_date']!r}")
    plain = json.loads(text)
    print("   читання без object_hook: ==", plain == original,
          "| report_date type:", type(plain["report_date"]).__name__)
    restored = json.loads(text, object_hook=dates_hook)
    print("   читання з object_hook:   ==", restored == original,
          "| all dates are date objects:", all_dates(restored))

    print("\n3) спосіб 2: власні функції dates_to_strings / strings_to_dates")
    with FILE_MANUAL.open("w", encoding="utf-8") as f:
        json.dump(dates_to_strings(original), f, indent=2, ensure_ascii=False)
    with FILE_MANUAL.open(encoding="utf-8") as f:
        restored = strings_to_dates(json.load(f))
    print(f"saved: {FILE_MANUAL.relative_to(SCRIPT_DIR).as_posix()}")
    print("   після читання:           ==", restored == original,
          "| all dates are date objects:", all_dates(restored))


if __name__ == "__main__":
    main()