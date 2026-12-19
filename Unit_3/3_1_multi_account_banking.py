# Name: Kuljeet Choure
# Roll Number: RU-25-10712
# Unit: Unit 3
# Question Number: 3.1 - Multi-Account Banking Application

"""Object-oriented multi-account banking CLI demonstrating encapsulation
(__balance, _account_number), class/static methods, overdraft protection,
and inter-account transfers."""

import datetime


class BankAccount:
    """Represents a bank account with encapsulated balance and audit history."""

    total_accounts: int = 0
    interest_rate: float = 4.5  # Annual percentage rate

    def __init__(self, account_number: str, holder_name: str, initial_balance: float = 0.0) -> None:
        if not self.validate_account_number(account_number):
            raise ValueError(
                "Invalid account number. Use 6-12 alphanumeric characters (e.g., ACC1001)."
            )
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self._account_number: str = account_number.upper()
        self.holder_name: str = holder_name.strip()
        self.__balance: float = float(initial_balance)
        self.transaction_history: list[str] = []

        BankAccount.total_accounts += 1
        self._log_transaction(f"Account opened with initial balance Rs. {self.__balance:.2f}")

    def _log_transaction(self, detail: str) -> None:
        """Append a timestamped entry to the account's transaction history."""
        stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transaction_history.append(f"[{stamp}] {detail}")

    @staticmethod
    def validate_account_number(acc_no: str) -> bool:
        """Validate account number format: 6-12 alphanumeric chars without spaces."""
        cleaned = acc_no.strip()
        return 6 <= len(cleaned) <= 12 and cleaned.isalnum()

    @classmethod
    def update_interest_rate(cls, new_rate: float) -> None:
        """Update bank-wide interest rate for all BankAccount instances."""
        if new_rate <= 0 or new_rate > 25:
            raise ValueError("Interest rate must be between 0% and 25%.")
        cls.interest_rate = float(new_rate)

    def get_account_number(self) -> str:
        """Return protected account number."""
        return self._account_number

    def get_balance(self) -> float:
        """Safely expose private __balance."""
        return self.__balance

    def deposit(self, amount: float) -> bool:
        """Deposit a positive amount into the account."""
        if amount <= 0:
            print("Deposit failed: amount must be greater than zero.")
            return False
        self.__balance += amount
        self._log_transaction(f"Deposited Rs. {amount:.2f} | Balance: Rs. {self.__balance:.2f}")
        print(f"Deposited Rs. {amount:.2f} into {self._account_number}. New balance: Rs. {self.__balance:.2f}")
        return True

    def withdraw(self, amount: float) -> bool:
        """Withdraw funds with strict overdraft protection."""
        if amount <= 0:
            print("Withdrawal failed: amount must be greater than zero.")
            return False
        if amount > self.__balance:
            print(
                f"Overdraft protection triggered on {self._account_number}: "
                f"requested Rs. {amount:.2f}, available Rs. {self.__balance:.2f}."
            )
            self._log_transaction(
                f"DECLINED withdrawal Rs. {amount:.2f} (Overdraft protection triggered)"
            )
            return False

        self.__balance -= amount
        self._log_transaction(f"Withdrew Rs. {amount:.2f} | Balance: Rs. {self.__balance:.2f}")
        print(f"Withdrew Rs. {amount:.2f} from {self._account_number}. Remaining balance: Rs. {self.__balance:.2f}")
        return True

    def transfer(self, target_account: "BankAccount", amount: float) -> bool:
        """Transfer amount from this account to another BankAccount object."""
        if not isinstance(target_account, BankAccount):
            print("Transfer failed: target must be a valid BankAccount.")
            return False
        if target_account is self:
            print("Transfer failed: source and destination accounts cannot be identical.")
            return False
        if amount <= 0:
            print("Transfer failed: amount must be greater than zero.")
            return False
        if amount > self.__balance:
            print(
                f"Transfer declined (Overdraft protection): available balance "
                f"Rs. {self.__balance:.2f} is less than Rs. {amount:.2f}."
            )
            return False

        self.__balance -= amount
        target_account.__balance += amount
        self._log_transaction(
            f"Transferred Rs. {amount:.2f} to {target_account._account_number} | "
            f"Balance: Rs. {self.__balance:.2f}"
        )
        target_account._log_transaction(
            f"Received Rs. {amount:.2f} from {self._account_number} | "
            f"Balance: Rs. {target_account.__balance:.2f}"
        )
        print(
            f"Transferred Rs. {amount:.2f} from {self._account_number} to "
            f"{target_account._account_number}."
        )
        return True

    def display_details(self) -> None:
        """Print account summary and transaction log."""
        print("\n" + "-" * 58)
        print(f"Account No    : {self._account_number}")
        print(f"Holder Name   : {self.holder_name}")
        print(f"Balance       : Rs. {self.__balance:.2f}")
        print(f"Interest Rate : {BankAccount.interest_rate:.2f}% p.a.")
        print("Transactions  :")
        for entry in self.transaction_history:
            print(f"  - {entry}")
        print("-" * 58)


def find_account(accounts: dict[str, BankAccount], prompt: str) -> BankAccount | None:
    """Lookup an existing account by account number."""
    acc_no = input(prompt).strip().upper()
    account = accounts.get(acc_no)
    if account is None:
        print(f"Account '{acc_no}' not found.")
    return account


def main() -> None:
    """Run the interactive multi-account banking CLI."""
    accounts: dict[str, BankAccount] = {
        "ACC1001": BankAccount("ACC1001", "Kuljeet Choure", 15000.0),
        "ACC1002": BankAccount("ACC1002", "Rohan Verma", 8500.0),
    }

    while True:
        print("\n" + "=" * 56)
        print("        UNIT 3.1: MULTI-ACCOUNT BANKING SYSTEM")
        print(f"  Active Accounts: {BankAccount.total_accounts} | Bank Rate: {BankAccount.interest_rate:.2f}%")
        print("=" * 56)
        print("  1. Create New Account")
        print("  2. Deposit Money")
        print("  3. Withdraw Money (Overdraft Protected)")
        print("  4. Transfer Funds Between Accounts")
        print("  5. View Account Details & Transaction History")
        print("  6. Update Bank Interest Rate (@classmethod)")
        print("  7. List All Accounts")
        print("  8. Exit")
        print("=" * 56)

        choice = input("Select an option (1-8): ").strip()
        if choice == "1":
            acc_no = input("Enter new account number (6-12 alphanumeric, e.g. ACC1003): ").strip().upper()
            if acc_no in accounts:
                print("An account with this number already exists.")
                continue
            name = input("Enter account holder name: ").strip()
            if not name:
                print("Holder name cannot be empty.")
                continue
            try:
                opening_bal = float(input("Enter initial deposit (Rs.): ").strip())
                accounts[acc_no] = BankAccount(acc_no, name, opening_bal)
                print(f"Created account {acc_no} for {name}.")
            except ValueError as err:
                print(f"Account creation error: {err}")

        elif choice == "2":
            acc = find_account(accounts, "Enter account number to deposit into: ")
            if acc:
                try:
                    amt = float(input("Enter deposit amount (Rs.): ").strip())
                    acc.deposit(amt)
                except ValueError:
                    print("Invalid numeric amount.")

        elif choice == "3":
            acc = find_account(accounts, "Enter account number to withdraw from: ")
            if acc:
                try:
                    amt = float(input("Enter withdrawal amount (Rs.): ").strip())
                    acc.withdraw(amt)
                except ValueError:
                    print("Invalid numeric amount.")

        elif choice == "4":
            src = find_account(accounts, "Enter source account number: ")
            if not src:
                continue
            dst = find_account(accounts, "Enter destination account number: ")
            if not dst:
                continue
            try:
                amt = float(input("Enter transfer amount (Rs.): ").strip())
                src.transfer(dst, amt)
            except ValueError:
                print("Invalid numeric amount.")

        elif choice == "5":
            acc = find_account(accounts, "Enter account number to inspect: ")
            if acc:
                acc.display_details()

        elif choice == "6":
            try:
                rate = float(input("Enter new annual bank interest rate (%): ").strip())
                BankAccount.update_interest_rate(rate)
                print(f"Updated bank interest rate to {BankAccount.interest_rate:.2f}%.")
            except ValueError as err:
                print(f"Update failed: {err}")

        elif choice == "7":
            print("\n--- All Bank Accounts ---")
            for acc in accounts.values():
                print(
                    f"  {acc.get_account_number():<10} | {acc.holder_name:<20} | "
                    f"Rs. {acc.get_balance():>10.2f}"
                )

        elif choice == "8":
            print("Exiting Multi-Account Banking System. Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-8.")


if __name__ == "__main__":
    main()
