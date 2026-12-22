from abc import ABC, abstractmethod
from datetime import datetime


# Abstract Base Class
class BankAccount(ABC):

    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.__balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transactions.append(
                f"Deposited Rs.{amount} - {datetime.now()}"
            )
            print("Amount deposited successfully!")
        else:
            print("Enter a valid amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid amount.")
        elif amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            self.transactions.append(
                f"Withdrawn Rs.{amount} - {datetime.now()}"
            )
            print("Amount withdrawn successfully!")

    def get_balance(self):
        return self.__balance

    def show_history(self):
        print("\n--- Transaction History ---")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for transaction in self.transactions:
                print(transaction)

    @abstractmethod
    def account_type(self):
        pass

    def display_details(self):
        print("\n--- Account Details ---")
        print("Name:", self.name)
        print("Account Number:", self.account_number)
        print("Account Type:", self.account_type())
        print("Balance: Rs.", self.get_balance())


# Inheritance
class SavingsAccount(BankAccount):

    def account_type(self):
        return "Savings Account"


# Bank Management Class
class Bank:

    def __init__(self):
        self.accounts = {}

    def create_account(self):
        name = input("Enter account holder name: ")
        account_number = input("Enter account number: ")

        if not name.strip() or not account_number.strip():
            print("Name and account number cannot be empty.")
            return

        if account_number in self.accounts:
            print("Account number already exists!")
            return

        account = SavingsAccount(name, account_number)
        self.accounts[account_number] = account

        print("Account created successfully!")

    def find_account(self):
        account_number = input("Enter account number: ")
        account = self.accounts.get(account_number)

        if account is None:
            print("Account not found!")
            return None

        return account

    def run(self):
        while True:
            print("\n===== PYTHON BANKING SYSTEM =====")
            print("1. Create Account")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Check Balance")
            print("5. Transaction History")
            print("6. Account Details")
            print("7. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.create_account()

            elif choice == "2":
                account = self.find_account()
                if account:
                    try:
                        amount = float(input("Enter deposit amount: "))
                        account.deposit(amount)
                    except ValueError:
                        print("Please enter a valid number.")

            elif choice == "3":
                account = self.find_account()
                if account:
                    try:
                        amount = float(input("Enter withdrawal amount: "))
                        account.withdraw(amount)
                    except ValueError:
                        print("Please enter a valid number.")

            elif choice == "4":
                account = self.find_account()
                if account:
                    print("Available Balance: Rs.", account.get_balance())

            elif choice == "5":
                account = self.find_account()
                if account:
                    account.show_history()

            elif choice == "6":
                account = self.find_account()
                if account:
                    account.display_details()

            elif choice == "7":
                print("Thank you for using Python Banking System!")
                break

            else:
                print("Invalid choice! Try again.")


# Main Program
if __name__ == "__main__":
    bank = Bank()
    bank.run()