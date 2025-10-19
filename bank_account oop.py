# bank_account.py

# -------------------------------
# A Simple Bank Account System
# Author: Your Name
# Created: 2025-10-19
# Description: OOP-based simulation of bank operations like deposit, withdraw, transfer, and account details.
# -------------------------------

class BankAccount:
    """
    A class to represent a bank account.
    """
    def __init__(self, account_number, name, balance=0):
        self.account = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        """
        Deposits the specified amount into the account.
        """
        if amount > 0:
            self.balance += amount
            print(f"${amount} deposited successfully. New Balance: ${self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        """
        Withdraws the specified amount from the account if sufficient balance is available.
        """
        if amount > self.balance:
            print("Insufficient balance.")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        else:
            self.balance -= amount
            print(f"${amount} withdrawn successfully. New Balance: ${self.balance}")

    def transfer(self, target_account, amount):
        """
        Transfers the specified amount to another BankAccount object.
        """
        if amount <= 0:
            print("Transfer amount must be positive.")
            return

        if amount > self.balance:
            print("Transfer failed. Insufficient balance.")
            return

        self.balance -= amount
        target_account.balance += amount
        print(f"${amount} transferred from {self.name} to {target_account.name}.")
        print(f"Your new balance: ${self.balance}")

    def account_details(self):
        """
        Prints the account details.
        """
        print("\n--- Account Details ---")
        print(f"Account Number: {self.account}")
        print(f"Account Holder: {self.name}")
        print(f"Balance: ${self.balance}")
        print("------------------------\n")


# -------------------------------
# Example Usage (can be moved to another file for testing)
# -------------------------------

if __name__ == "__main__":
    # Create two accounts
    account1 = BankAccount("12345", "Dinesh", 5000)
    account2 = BankAccount("67890", "Ravi", 3000)

    # Display initial details
    account1.account_details()
    account2.account_details()

    # Perform some operations
    account1.deposit(2000)
    account1.withdraw(1500)
    account1.transfer(account2, 1000)

    # Final account summaries
    account1.account_details()
    account2.account_details()
