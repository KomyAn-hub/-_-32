from task3 import Wallet as BaseWallet


class Wallet(BaseWallet):
    def __del__(self):
        try:
            owner = self.owner
        except AttributeError:
            return
        print(f"wallet of {owner} deleted")


OWNER = "Anna Havula"


def main():
    print("1) del wallet")
    wallet = Wallet(OWNER + " (1)", 100)
    print("before del")
    del wallet
    print("after del\n")

    print("2) друге посилання other = wallet, видаляємо одне")
    wallet = Wallet(OWNER + " (2)", 100)
    other = wallet
    print("before del wallet")
    del wallet
    print("after del wallet (обʼєкт ще живий):", other.owner)
    print("before del other")
    del other
    print("after del other\n")

    print("3) кінець програми (див. нижче, після рядка 'program end')")


if __name__ == "__main__":
    main()
    last = Wallet(OWNER + " (3)", 100)
    print("program end")