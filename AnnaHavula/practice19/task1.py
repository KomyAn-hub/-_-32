import math

class Wallet:
    def __init__(self, owner, balance):
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("owner name can not be empty")
        if isinstance(balance, bool) or not isinstance(balance, (int, float)):
            raise TypeError("start balance must be a number")
        if not math.isfinite(balance):
            raise ValueError("start balance must be a finite number")
        if balance < 0:
            raise ValueError(f"start balance can not be negative: {balance}")

        self.owner = owner.strip()
        self.balance = round(balance, 2)


OWNER = "Anna Havula"
START_BALANCE = 1500.456


def create(owner, balance):
    try:
        wallet = Wallet(owner, balance)
    except ValueError as err:
        print(f"cannot create wallet ({owner!r}, {balance}): {err}")
        return None
    print(f"created: {wallet.owner}, balance {wallet.balance:.2f}")
    return wallet


def main():
    good = create(OWNER, START_BALANCE)
    bad_owner = create("   ", 100)
    bad_balance = create(OWNER, -50)

    print()
    print("good wallet exists:       ", good is not None)
    print("empty owner wallet exists:", bad_owner is not None)
    print("negative balance exists:  ", bad_balance is not None)


if __name__ == "__main__":
    main()