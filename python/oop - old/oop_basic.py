class BankAccount:
    """A simple blueprint for a bank account."""

    owner: str = "Unknown"
    balance: float = 0.0

    def deposit(self, amount: float) -> float:
        """Add money to this account and return the updated balance."""
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError("Deposit amount must be a number.")
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than 0.")

        self.balance += amount
        return self.balance


if __name__ == "__main__":
    # Creating two separate objects (instances) from the same class
    akshat_acc = BankAccount()
    akshat_acc.owner = "Akshat"
    akshat_acc.balance = 1000.0

    riya_acc = BankAccount()
    riya_acc.owner = "Riya"
    riya_acc.balance = 500.0

    new_bal = akshat_acc.deposit(250.0)
    print(f"{akshat_acc.owner}'s balance: ₹{new_bal:.2f}")
    print(f"{riya_acc.owner}'s balance: ₹{riya_acc.balance:.2f}")
    print("Is akshat_acc a BankAccount?", isinstance(akshat_acc, BankAccount))