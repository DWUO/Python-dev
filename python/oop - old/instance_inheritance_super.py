class BankAccount:
    """Parent class representing a standard bank account."""

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("Owner must be a non-empty string.")
        if not isinstance(balance, (int, float)) or isinstance(balance, bool) or balance < 0:
            raise ValueError("Initial balance must be a non-negative number.")

        self.owner: str = owner.strip().title()
        self.balance: float = float(balance)

    def deposit(self, amount: float) -> float:
        """Instance method: adds money to this account."""
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError("Deposit amount must be a number.")
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than 0.")

        self.balance += float(amount)
        return self.balance

    def withdraw(self, amount: float) -> float:
        """Instance method: removes money if sufficient funds exist."""
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError("Withdrawal amount must be a number.")
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than 0.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")

        self.balance -= float(amount)
        return self.balance


class SavingsAccount(BankAccount):
    """Child class that inherits from BankAccount and adds interest."""

    def __init__(self, owner: str, balance: float = 0.0, interest_rate: float = 0.04) -> None:
        super().__init__(owner, balance)  # Parent sets & validates owner + balance!
        if not isinstance(interest_rate, (int, float)) or isinstance(interest_rate, bool) or interest_rate < 0:
            raise ValueError("Interest rate must be a non-negative number.")

        self.interest_rate: float = float(interest_rate)

    def apply_interest(self) -> float:
        """Instance method unique to SavingsAccount."""
        interest = self.balance * self.interest_rate
        self.balance += interest
        return self.balance


if __name__ == "__main__":
    sav = SavingsAccount("  akshat ", 1000.0, interest_rate=0.05)
    sav.deposit(500.0)        # Inherited from BankAccount!
    sav.withdraw(200.0)       # Inherited from BankAccount!
    new_bal = sav.apply_interest()  # Defined on SavingsAccount

    print(f"{sav.owner}'s final balance: ₹{new_bal:.2f}")
    print("Is sav a SavingsAccount?", isinstance(sav, SavingsAccount))
    print("Is sav also a BankAccount?", isinstance(sav, BankAccount))