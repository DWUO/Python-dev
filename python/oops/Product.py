class Product:
    """Represents a catalog product with validation, factory, and dunder methods."""

    def __init__(self, sku: str, price: float) -> None:
        self._validate_sku(sku)
        self._validate_price(price)
        self.sku: str = sku.strip().upper()
        self.price: float = float(price)

    @staticmethod
    def _validate_sku(sku: str) -> None:
        if not isinstance(sku, str):
            raise TypeError("sku must be a string.")
        if not sku.strip():
            raise ValueError("sku cannot be empty.")

    @staticmethod
    def _validate_price(price: float) -> None:
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise TypeError("price must be a number.")
        if price <= 0:
            raise ValueError("price must be greater than 0.")

    @classmethod
    def from_string(cls, raw: str) -> "Product":
        """Alternative constructor parsing 'SKU:PRICE'."""
        if not isinstance(raw, str):
            raise TypeError("raw input must be a string.")
        parts = raw.split(":")
        if len(parts) != 2:
            raise ValueError("raw input must be in 'SKU:PRICE' format.")
        sku_part, price_part = parts[0], float(parts[1])
        return cls(sku_part, price_part)

    def __str__(self) -> str:
        return f"{self.sku} (${self.price:.2f})"

    def __repr__(self) -> str:
        return f"Product(sku={self.sku!r}, price={self.price!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.sku == other.sku and self.price == other.price


if __name__ == "__main__":
    p1 = Product("kb-75", 4299)
    p2 = Product.from_string("KB-75:4299")

    print("str :", p1)
    print("repr:", repr(p2))
    print("same?", p1 == p2)