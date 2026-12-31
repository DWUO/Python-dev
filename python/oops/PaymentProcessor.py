from typing import Protocol


class PaymentProcessor(Protocol):
    """Any object with a pay(amount) -> str method satisfies this (duck typing)."""

    def pay(self, amount: float) -> str: ...


class BasePayment:
    def __init__(self, account_id: str) -> None:
        if not isinstance(account_id, str):
            raise TypeError("account_id must be a string.")
        if not account_id.strip():
            raise ValueError("account_id cannot be empty.")
        self.account_id: str = account_id.strip()

    def pay(self, amount: float) -> str:
        raise NotImplementedError("Subclasses must implement pay().")


class CardPayment(BasePayment):
    def pay(self, amount: float) -> str:
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("amount must be a number.")
        if amount <= 0:
            raise ValueError("amount must be greater than 0.")
        return f"Charged ${amount:.2f} to Card ({self.account_id})."


class UPIPayment(BasePayment):
    def pay(self, amount: float) -> str:
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("amount must be a number.")
        if amount <= 0:
            raise ValueError("amount must be greater than 0.")
        return f"Sent ${amount:.2f} via UPI ({self.account_id})."


class CashRegister:
    """Unrelated class (does NOT inherit BasePayment) — works via Duck Typing!"""

    def pay(self, amount: float) -> str:
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("amount must be a number.")
        if amount <= 0:
            raise ValueError("amount must be greater than 0.")
        return f"Accepted ${amount:.2f} in physical cash."


def process_checkout(method: PaymentProcessor, amount: float) -> None:
    """Works with ANY object that implements .pay(amount) -> str."""
    print(method.pay(amount))


if __name__ == "__main__":
    methods: list[PaymentProcessor] = [
        CardPayment("VISA-4242"),
        UPIPayment("akshat@upi"),
        CashRegister(),
    ]
    for m in methods:
        process_checkout(m, 49.99)