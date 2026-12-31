class BaseUser:
    """Base user model with shared identity validation."""

    def __init__(self, username: str, email: str) -> None:
        if not isinstance(username, str) or not isinstance(email, str):
            raise TypeError("username and email must be strings.")
        if not username.strip():
            raise ValueError("username cannot be empty.")
        if "@" not in email or not email.strip():
            raise ValueError("email must be a valid email address.")

        self.username: str = username.strip()
        self.email: str = email.strip().lower()

    def describe(self) -> str:
        return f"{self.username} <{self.email}>"


class AuditMixin:
    """Small mixin that adds audit formatting capability."""

    def format_audit(self, action: str) -> str:
        if not isinstance(action, str) or not action.strip():
            raise ValueError("action must be a non-empty string.")
        return f"[AUDIT] {self.username}: {action.strip()}"


class AdminUser(AuditMixin, BaseUser):
    """Privileged user that inherits BaseUser data and AuditMixin behavior."""

    def __init__(self, username: str, email: str, level: int = 1) -> None:
        super().__init__(username, email)

        if isinstance(level, bool) or not isinstance(level, int):
            raise TypeError("level must be an integer.")
        if not (1 <= level <= 5):
            raise ValueError("level must be between 1 and 5.")

        self.level: int = level


if __name__ == "__main__":
    admin = AdminUser("akshat_dev", "Akshat@Corp.com", level=3)
    print(admin.describe())
    print(admin.format_audit("deleted stale cache"))
    print("MRO:", [cls.__name__ for cls in AdminUser.__mro__])