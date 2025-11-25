from abc import ABC,abstractmethod

# Step 1: Define common interface
class Notification:
    def send(self, message):
        raise NotImplementedError


class NotificationFactory(ABC):
    """Abstract class with factory method"""

    @abstractmethod
    def create_notification(self) -> Notification:
        """Factory method - subclasses implement this"""
        pass

    def send_notification(self, message: str):
        """Template method using factory method"""
        notification = self.create_notification()
        notification.send(message)
        self.log(f"Sent via {notification.__class__.__name__}")

    def log(self, message: str):
        print(f"[LOG] {message}")

# Step 2: Concrete implementations
class EmailNotification(Notification):
    def __init__(self, email):
        self.email = email

    def send(self, message):
        print(f"Email to {self.email}: {message}")


class SMSNotification(Notification):
    def __init__(self, phone):
        self.phone = phone

    def send(self, message):
        print(f"SMS to {self.phone}: {message}")


class PushNotification(Notification):
    def __init__(self, device_id):
        self.device_id = device_id

    def send(self, message):
        print(f"Push to {self.device_id}: {message}")

class DiscordNotification(Notification):
    def __init__(self, device_id):
        self.device_id = device_id

    def send(self, message):
        print(f"Discord to {self.device_id}: {message}")


class EmailNotificationFactory(NotificationFactory):

    def create_notification(self) -> Notification:
        return EmailNotification("user@example.com")


class SMSNotificationFactory(NotificationFactory):

    def create_notification(self) -> Notification:
        return SMSNotification("+1234567890")


class PushNotificationFactory(NotificationFactory):
    def create_notification(self) -> Notification:
        return PushNotification("device_123")

class DiscordNotificationFactory(NotificationFactory):
    def create_notification(self) -> Notification:
        return DiscordNotification("discord_123")


def notify_user(service: NotificationFactory, message: str):
    # service.send_notification(message)
    service.log(message)

email_service = EmailNotificationFactory()
sms_service = SMSNotificationFactory()
push_service = PushNotificationFactory()
discord_service = DiscordNotificationFactory()


notify_user(email_service, "Hello via Email")
notify_user(sms_service, "Hello via SMS")
notify_user(push_service,"my push message")
notify_user(discord_service,"my discord message")
