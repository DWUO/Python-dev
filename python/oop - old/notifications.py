class Notifications:
    """Base class for notification channels."""

    def __init__(self, recipient: str) -> None:
        if not isinstance(recipient, str):
            raise TypeError("Recipient must be a string.")
        if not recipient.strip():
            raise ValueError("Recipient must be a non-empty string.")
        self.recipient = recipient.strip()

    def send(self, message: str) -> str:
        if not isinstance(message, str):
            raise TypeError("Message must be in string format.")
        if not message.strip():
            raise ValueError("Message must be a non-empty string!")
        return f"To {self.recipient}: {message.strip()}"


class EmailNotifications(Notifications):
    """Overrides send() to add an [Email] prefix."""

    def send(self, message: str) -> str:
        formatted = super().send(message)
        return f"[Email] {formatted}"


class SMSNotification(Notifications):
    """Overrides send() to enforce a 160-character limit and add an [SMS] prefix."""

    def send(self, message: str) -> str:
        formatted = super().send(message)
        if len(message.strip()) > 160:
            raise ValueError("Message is too long!!")
        return f"[SMS] {formatted}"


class ConsoleLogger:
    """Unrelated class (duck typing) that implements send(message)."""

    def send(self, message: str) -> str:
        if not isinstance(message, str):
            raise TypeError("Message must be in string format.")
        if not message.strip():
            raise ValueError("Message must be a non-empty string!")
        return f"[LOG] {message.strip()}"


def broadcast(channels: list, message: str) -> None:
    """Polymorphic function: sends message to every channel with a .send() method."""
    for channel in channels:
        if not hasattr(channel, "send"):
            raise TypeError("Channels must implement .send() method")
        print(channel.send(message))


if __name__ == "__main__":
    channels = [
        EmailNotifications("a@b.com"),
        SMSNotification("+919999999999"),
        ConsoleLogger(),
    ]
    broadcast(channels, "Server restarted!")

    long_sms = SMSNotification("+919999999999")
    try:
        long_sms.send("x" * 161)
    except ValueError as err:
        print(f"Caught expected error: {err}")