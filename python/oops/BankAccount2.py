class BankAccount:
    """Encapsulated account using _protected, __mangled, and @property."""

    def __init__(self, owner: str, balance: float, pin: str) -> None:
        if not isinstance(owner, str):
            raise TypeError("owner must be a string.")
        if not owner.strip():
            raise ValueError("owner cannot be empty.")

        self._owner: str = owner.strip()
        self.__pin: str = self._validate_pin(pin)  # name-mangled -> _BankAccount__pin
        self._balance: float = 0.0
        self.balance = balance  # triggers @balance.setter automatically!

    @staticmethod
    def _validate_pin(pin: str) -> str:
        if not isinstance(pin, str):
            raise TypeError("pin must be a string.")
        if len(pin) != 4 or not pin.isdigit():
            raise ValueError("pin must be exactly 4 digits.")
        return pin

    @property
    def owner(self) -> str:
        """Read-only property (no setter defined)."""
        return self._owner

    @property
    def balance(self) -> float:
        """Getter: runs when reading acc.balance."""
        return self._balance

    @balance.setter
    def balance(self, value: float) -> None:
        """Setter: runs when assigning acc.balance = value."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("balance must be a number.")
        if value < 0:
            raise ValueError("balance cannot be negative.")
        self._balance = float(value)

    def verify_pin(self, candidate: str) -> bool:
        return isinstance(candidate, str) and candidate == self.__pin


if __name__ == "__main__":
    acc = BankAccount("Akshat", 500, "1234")
    print(acc.owner, acc.balance)

    acc.balance = 750.5
    print("Updated balance:", acc.balance)
    print("PIN valid?", acc.verify_pin("1234"))
    print("Internal dict keys:", list(acc.__dict__.keys()))