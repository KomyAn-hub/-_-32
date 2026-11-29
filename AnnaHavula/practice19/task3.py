import math


class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    @property
    def owner(self):
        return self.__owner

    @owner.setter
    def owner(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("owner name can not be empty")
        self.__owner = value.strip()

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("balance must be a number")
        if not math.isfinite(value):
            raise ValueError("balance must be a finite number")
        if value < 0:
            raise ValueError("balance can not be negative")
        self.__balance = round(value, 2)

    @property
    def is_empty(self):
        return self.__balance == 0

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self.balance = self.__balance + amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdraw amount must be positive")
        if amount > self.__balance:
            raise ValueError(
                f"not enough money: balance {self.__balance:.2f}, need {amount:.2f}")
        self.balance = self.__balance - amount


OWNER = "Anna Havula"
START_BALANCE = 1500

def try_it(description, action):
    try:
        action()
    except (ValueError, TypeError, AttributeError) as err:
        print(f"{description} -> {type(err).__name__}: {err}")
    else:
        print(f"{description} -> ok")


def main():
    wallet = Wallet(OWNER, START_BALANCE)
    print(wallet.balance)
    wallet.balance = 1200.555
    print(wallet.balance)

    print()

    def set_balance(value):
        wallet.balance = value

    def set_owner(value):
        wallet.owner = value

    def set_is_empty():
        wallet.is_empty = True

    try_it("wallet.balance = -5", lambda: set_balance(-5))
    try_it("wallet.owner = ''", lambda: set_owner(""))
    try_it("wallet.is_empty = True", set_is_empty)
    print("balance after failed assignments:", wallet.balance)

    print()
    print("is_empty:", wallet.is_empty)
    wallet.withdraw(wallet.balance)
    print("after withdrawing everything: balance", wallet.balance,
          "is_empty", wallet.is_empty)


if __name__ == "__main__":
    main()