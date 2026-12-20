# Name: Abhinav Kumar | Roll No.: RU-25-10043 | Unit: 3 | Question: 3.1
"""Bank account system demonstrating encapsulation and class/static methods."""

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_no, holder, balance=0.0):
        if not self.validate_account_number(account_no):
            raise ValueError("Account number must contain 6-12 digits.")
        self._account_no = account_no
        self.holder = holder
        self.__balance = float(balance)
        self.history = ["Account opened"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0: raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0: raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.history.append(f"Deposited ₹{amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0: raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance: raise ValueError("Insufficient balance; overdraft blocked.")
        self.__balance -= amount
        self.history.append(f"Withdrew ₹{amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(f"Transferred ₹{amount:.2f} to {other._account_no}")

    def get_balance(self):
        return self.__balance

    def display(self):
        print(f"{self._account_no} | {self.holder} | Balance: ₹{self.__balance:.2f}")

accounts = {}
while True:
    print("\n1.Open 2.Deposit 3.Withdraw 4.Transfer 5.Display 6.Update interest 0.Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "1":
            number = input("6-12 digit account number: ")
            if number in accounts: raise ValueError("Account already exists.")
            name = input("Holder name: ")
            balance = float(input("Opening balance: "))
            accounts[number] = BankAccount(number, name, balance)
            print("Account created.")
        elif choice in {"2", "3"}:
            number = input("Account number: ")
            account = accounts[number]
            amount = float(input("Amount: "))
            account.deposit(amount) if choice == "2" else account.withdraw(amount)
            print("Transaction successful.")
        elif choice == "4":
            source, target = input("From account: "), input("To account: ")
            accounts[source].transfer(accounts[target], float(input("Amount: ")))
            print("Transfer successful.")
        elif choice == "5":
            for account in accounts.values():
                account.display()
                print("History:", account.history)
            print("Total accounts:", BankAccount.total_accounts, "Interest rate:", BankAccount.interest_rate)
        elif choice == "6":
            BankAccount.update_interest_rate(float(input("New annual rate (e.g. 0.05): ")))
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
    except (ValueError, KeyError) as error:
        print("Error:", error)
