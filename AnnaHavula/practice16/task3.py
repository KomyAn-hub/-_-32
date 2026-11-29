import json
import math
import sys
from pathlib import Path

NAME = "Anna"
SURNAME = "Havula"
GROUP = "IT-32"
MONTHLY_LIMIT = 6000

SCRIPT_DIR = Path(__file__).resolve().parent
SETTINGS_FILE = SCRIPT_DIR / "settings.json"
CSV_FILE = SCRIPT_DIR / "data" / "expenses.csv"

DEFAULTS = {
    "owner": f"{NAME} {SURNAME}",
    "group": GROUP,
    "currency": "UAH",
    "monthly_limit": MONTHLY_LIMIT,
    "categories": ["food", "transport", "fun"],
}


def validate(settings):
    if not isinstance(settings, dict):
        raise ValueError("settings must be a JSON object")
    for key in DEFAULTS:
        if key not in settings:
            raise ValueError(f"missing key {key!r}")
    for key in ("owner", "group", "currency"):
        if not isinstance(settings[key], str) or not settings[key].strip():
            raise ValueError(f"{key!r} must be a non-empty string")
    limit = settings["monthly_limit"]
    if isinstance(limit, bool) or not isinstance(limit, (int, float)) \
            or not math.isfinite(limit) or limit < 0:
        raise ValueError("'monthly_limit' must be a non-negative number")
    categories = settings["categories"]
    if not isinstance(categories, list) or not all(isinstance(c, str) for c in categories):
        raise ValueError("'categories' must be a list of strings")


def total_spent(path):
    amounts = []
    with path.open(encoding="utf-8-sig") as f:
        for number, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                amounts.append(float(line.split(";")[2].strip().replace(",", ".")))
            except (IndexError, ValueError):
                print(f"warning: line {number} skipped: {line}", file=sys.stderr)
    return math.fsum(amounts)


def main():
    print(f"{NAME} {SURNAME}, {GROUP}")

    if not SETTINGS_FILE.exists():
        with SETTINGS_FILE.open("w", encoding="utf-8") as f:
            json.dump(DEFAULTS, f, indent=2, ensure_ascii=False)
            f.write("\n")
        print("settings.json not found, default created")
        return

    try:
        with SETTINGS_FILE.open(encoding="utf-8-sig") as f:
            settings = json.load(f)
        validate(settings)
    except json.JSONDecodeError as err:  # має стояти перед ValueError: це його підклас
        print(f"error: settings.json is broken at line {err.lineno}, "
              f"column {err.colno}: {err.msg}", file=sys.stderr)
        sys.exit(1)
    except ValueError as err:
        print(f"error: settings.json: {err}", file=sys.stderr)
        sys.exit(1)
    except OSError as err:
        print(f"error: cannot read settings.json: {err}", file=sys.stderr)
        sys.exit(1)

    try:
        spent = total_spent(CSV_FILE)
    except OSError as err:
        print(f"error: cannot read {CSV_FILE.name}: {err}", file=sys.stderr)
        sys.exit(1)

    currency = settings["currency"]
    limit = settings["monthly_limit"]
    left = limit - spent

    print(f"owner: {settings['owner']}, group: {settings['group']}, "
          f"categories: {', '.join(settings['categories'])}")
    print(f"limit: {limit:.2f} {currency}, spent: {spent:.2f} {currency}, "
          f"left: {left:.2f} {currency}")
    if left < 0:
        print(f"over the limit by {-left:.2f} {currency}")


if __name__ == "__main__":
    main()