class Wallet:
    def __init__(self, owner, balance):
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("owner name can not be empty")
        if balance < 0:
            raise ValueError(f"start balance can not be negative: {balance}")

        self.owner = owner.strip()
        self.__balance = round(balance, 2)

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self.__balance = round(self.__balance + amount, 2)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdraw amount must be positive")
        if amount > self.__balance:
            raise ValueError(
                f"not enough money: balance {self.__balance:.2f}, need {amount:.2f}")
        self.__balance = round(self.__balance - amount, 2)

OWNER = "Anna Havula"
START_BALANCE = 1500

def main():
    wallet = Wallet(OWNER, START_BALANCE)
    print("start:", wallet.get_balance())
    wallet.deposit(500)
    print("after deposit(500):", wallet.get_balance())
    wallet.withdraw(300)
    print("after withdraw(300):", wallet.get_balance())
    try:
        wallet.withdraw(5000)
    except ValueError as err:
        print("withdraw(5000) ->", err)

    print("\n1) читаємо wallet.__balance")
    try:
        print(wallet.__balance)
    except AttributeError as err:
        print("AttributeError:", err)

    print("\n2) читаємо wallet._Wallet__balance")
    print(wallet._Wallet__balance)
    print("wallet.__dict__ =", wallet.__dict__)

    print("\n3) це не повний захист: значення можна змінити в обхід методів")
    wallet._Wallet__balance = -1000
    print("wallet._Wallet__balance =", wallet._Wallet__balance)


if __name__ == "__main__":
    main()