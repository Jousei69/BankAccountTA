# ==============================
# Account Class
# ==============================
class Account:
    def __init__(self, init_balance: float):
        self.__balance = init_balance

    def getBalance(self) -> float:
        return self.__balance

    def deposit(self, amt: float) -> bool:
        if amt > 0:
            self.__balance += amt
            return True
        return False

    def withdraw(self, amt: float) -> bool:
        if 0 < amt <= self.__balance:
            self.__balance -= amt
            return True
        return False


# ==============================
# Customer Class
# ==============================
class Customer:
    def __init__(self, f: str, l: str):
        self.__firstName = f
        self.__lastName = l
        self.__account = None

    def getFirstName(self) -> str:
        return self.__firstName

    def getLastName(self) -> str:
        return self.__lastName

    def getAccount(self) -> Account:
        return self.__account

    def setAccount(self, acct: Account):
        self.__account = acct


# ==============================
# Bank Class
# ==============================
class Bank:
    def __init__(self, bName: str):
        self.__bankName = bName
        self.__customers = []
        self.__numberOfCustomers = 0

    def addCustomer(self, f: str, l: str):
        customer = Customer(f, l)
        self.__customers.append(customer)
        self.__numberOfCustomers += 1

    def getNumOfCustomers(self) -> int:
        return self.__numberOfCustomers

    def getCustomer(self, index: int) -> Customer:
        if 0 <= index < len(self.__customers):
            return self.__customers[index]
        return None


# ==============================
# Example Usage
# ==============================
if __name__ == "__main__":
    bank = Bank("AI Bank")

    bank.addCustomer("Alice", "Smith")
    bank.addCustomer("Bob", "Johnson")

    # Assign accounts
    c1 = bank.getCustomer(0)
    c1.setAccount(Account(1000))

    c2 = bank.getCustomer(1)
    c2.setAccount(Account(500))

    # Perform transactions
    c1.getAccount().deposit(200)
    c2.getAccount().withdraw(100)

    # Display results
    print(f"Number of customers: {bank.getNumOfCustomers()}")
    print(f"{c1.getFirstName()} balance: {c1.getAccount().getBalance()}")
    print(f"{c2.getFirstName()} balance: {c2.getAccount().getBalance()}")
