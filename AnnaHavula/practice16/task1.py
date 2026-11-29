import json
import math
import sys
from pathlib import Path

NAME = "Anna"
SURNAME = "Havula"
GROUP = "IT-32"

SCRIPT_DIR = Path(__file__).resolve().parent
CSV_FILE = SCRIPT_DIR / "data" / "expenses.csv"
JSON_FILE = SCRIPT_DIR / "data" / "expenses.json"


def load_records(path):
    records = []
    with path.open(encoding="utf-8-sig") as f:
        for number, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                parts = [part.strip() for part in line.split(";")]
                if len(parts) != 4:
                    raise ValueError(f"expected 4 fields, got {len(parts)}")
                date, category, amount_text, comment = parts
                amount = float(amount_text.replace(",", "."))
                if not math.isfinite(amount):
                    raise ValueError("amount is not finite")
            except ValueError as err:
                print(f"warning: line {number} skipped ({err}): {line}", file=sys.stderr)
                continue
            records.append({"date": date, "category": category,
                            "amount": amount, "comment": comment})
    return records


def main():
    print(f"{NAME} {SURNAME}, {GROUP}")

    try:
        records = load_records(CSV_FILE)
        with JSON_FILE.open("w", encoding="utf-8") as f:
            json.dump(records, f, indent=2, ensure_ascii=False)
            f.write("\n")
    except OSError as err:
        print(f"error: {err}", file=sys.stderr)
        sys.exit(1)

    size = JSON_FILE.stat().st_size
    print(f"records: {len(records)}")
    print(f"saved: {JSON_FILE.relative_to(SCRIPT_DIR).as_posix()} ({size} bytes)")


if __name__ == "__main__":
    main()