import math
class BankAccount:
    def __init__(self, owner, balance, is_active=True):

        if not isinstance(is_active, bool):
            raise TypeError("Account status must be a bool value.")

        self.owner = owner
        self._history = []
        self._is_active = True

        self.balance = balance
        self.is_active = is_active

    @staticmethod
    def _validate_number(value, field_name):

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{field_name} must be a number.")

        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError(f"{field_name} must be finite.")

    def _ensure_active(self):

        if not self.is_active:
            raise ValueError("Account is blocked.")

    @property
    def is_active(self):
        return self._is_active

    @is_active.setter
    def is_active(self, value):

        if not isinstance(value, bool):
            raise TypeError("Account status must be a bool value.")

        if self._is_active is False and value is True:
            raise ValueError("A closed account cannot be reactivated.")

        self._is_active = value

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):

        self._ensure_active()
        self._validate_number(value, "Balance")

        if value < 0:
            raise ValueError("Balance cannot be negative.")

        self._balance = value



    def deposit(self, amount):

        self._ensure_active()
        self._validate_number(amount, "Deposit amount")

        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.balance += amount

        self._history.append(f"Deposit: {amount}")

    def deposite(self, amount):
        self.deposit(amount)

    def withdraw(self, amount):

        self._ensure_active()
        self._validate_number(amount, "Withdrawal amount")

        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.balance:
            raise ValueError("Insufficient balance.")

        self.balance -= amount

        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"

    def __repr__(self):

        if self.is_active:
            return f"BankAccount({self.owner!r}, {self.balance!r})"

        return (
            f"BankAccount({self.owner!r}, "
            f"{self.balance!r}, is_active=False)"
        )

    def __eq__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance == other.balance

    def __lt__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance < other.balance

    def __gt__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance > other.balance

    def __add__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        combined_owner = f"{self.owner} & {other.owner}"
        combined_balance = self.balance + other.balance

        return BankAccount(combined_owner, combined_balance)

    def __iadd__(self, amount):

        self.deposit(amount)

        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0

def main():

    print("=" * 60)
    print("Bank Account Management System")
    print("=" * 60)

    print("\n1) Create the first account")

    account = BankAccount("Ali", 5000)

    print(account)
    print("Object representation:", repr(account))

    print("\n2) Test deposits, withdrawals and transaction history")

    account.deposit(2000)
    account.withdraw(1000)

    print("Transaction history:", account.history)
    print("First transaction:", account[0])
    print("Transaction count:", len(account))

    copied_history = account.history
    copied_history.append("Test transaction")

    print("Original history:", account.history)

    print("\n3) Test negative balance prevention")

    try:
        account.balance = -500

    except ValueError as error:
        print("Expected error:", error)

    print("\n4) Create the second account")

    acc2 = BankAccount("Reza", 3000)

    print(acc2)

    print("\n5) Test comparison operators")

    print("account == acc2:", account == acc2)
    print("account > acc2:", account > acc2)
    print("account < acc2:", account < acc2)

    print("\n6) Test the addition operator")

    acc3 = account + acc2

    print("Combined account:", acc3)
    print("New account repr:", repr(acc3))

    print("\n7) Test the += operator")

    iadd_account = BankAccount("Test", 1000)

    iadd_account += 250

    print("After iadd:", iadd_account)
    print("Transaction history:", iadd_account.history)

    print("\n8) Test account deactivation")

    account.close_account()

    print("Account active status:", account.is_active)

    try:
        account.deposit(500)

    except ValueError as error:
        print("Expected deposit error:", error)

    try:
        account.withdraw(500)

    except ValueError as error:
        print("Expected withdrawal error:", error)

    try:
        account.balance = 7000

    except ValueError as error:
        print("Expected balance error:", error)

    try:
        account.is_active = True

    except ValueError as error:
        print("Expected reactivation error:", error)

    print("\n9) Test type conversion and boolean evaluation")

    print("Balance as float:", float(account))

    if account:
        print("The account is active and has a positive balance.")

    else:
        print("The account is inactive or its balance is zero.")

    empty_account = BankAccount("Sara", 0)

    print("Boolean value of the zero-balance account:", bool(empty_account))

    inactive_account = BankAccount("Reza", 2000, False)

    print("Inactive account representation:", repr(inactive_account))

    print("\nEnd of demonstration scenarios")

    print("=" * 60)

def interactive_menu():

    print("\nWelcome to Bank Account System")

    try:
        owner = input("Enter account owner's name: ")

        balance = float(input("Enter initial balance: "))

        account = BankAccount(owner, balance)

        print("\nAccount created successfully!")
        print(account)

    except (ValueError, TypeError) as error:

        print("Error:", error)
        return

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Show account information")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Show transaction history")
        print("5. Add money using +=")
        print("6. Compare with another account")
        print("7. Show float and bool values")
        print("8. Close account")
        print("9. Exit")
        print("================================")

        choice = input("Choose an option: ")

        if choice == "1":

            print("\nAccount information:")
            print(account)
            print("Account status:", account.is_active)

        elif choice == "2":

            try:
                amount = float(input("Enter deposit amount: "))

                account.deposit(amount)

                print("Deposit successful!")
                print("New balance:", account.balance)

            except (ValueError, TypeError) as error:

                print("Error:", error)

        elif choice == "3":

            try:
                amount = float(input("Enter withdrawal amount: "))

                account.withdraw(amount)

                print("Withdrawal successful!")
                print("New balance:", account.balance)

            except (ValueError, TypeError) as error:

                print("Error:", error)

        elif choice == "4":

            print("\nTransaction history:")

            if len(account) == 0:

                print("No transactions found.")

            else:

                for transaction in account.history:
                    print(transaction)

            print("Total transactions:", len(account))

        elif choice == "5":

            try:
                amount = float(input("Enter amount to add: "))

                account += amount

                print("Amount added successfully!")
                print("New balance:", account.balance)

            except (ValueError, TypeError) as error:

                print("Error:", error)

        elif choice == "6":

            try:
                second_owner = input("Enter second account owner: ")

                second_balance = float(
                    input("Enter second account balance: ")
                )

                acc2 = BankAccount(second_owner, second_balance)

                print("\nFirst account:", account)
                print("Second account:", acc2)

                print("Are balances equal?", account == acc2)

                print("Is first balance greater?", account > acc2)

                print("Is first balance smaller?", account < acc2)

                combined_account = account + acc2

                print("\nCombined account:")
                print(combined_account)

            except (ValueError, TypeError) as error:

                print("Error:", error)

        elif choice == "7":

            print("Balance as float:", float(account))
            print("Boolean account status:", bool(account))

        elif choice == "8":

            try:
                account.close_account()

                print("Account closed successfully.")

            except ValueError as error:

                print("Error:", error)

        elif choice == "9":

            print("\nThank you for using Bank Account System!")

            break

        else:

            print("Invalid option. Please try again.")


if __name__ == "__main__":

    main()

    interactive_menu()