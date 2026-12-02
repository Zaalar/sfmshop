from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message: str):
        pass

class EmailNotification(Notification):
    def __init__(self, email: str):
        self.email = email
    def send(self, message: str):
        self.message = message
        print(f"сообщение с текстом {self.message}: отправлено на почту{self.email}")

class SMSNotification(Notification):
    def __init__(self, phone_number: str):
        self.phone_number = phone_number
    def send(self, message: str):
        self.message = message
        print(f"сообщение с текстом {self.message}: отправлено на номер телефона {self.phone_number}")

def send_notifications(notifications: list[Notification], message: str) -> None:
    for notification in notifications:
        notification.send(message)

if __name__ == "__main__":
    notifications = [EmailNotification("a@mail.ru"), SMSNotification("+79001234567")]
    send_notifications(notifications, "Ваш заказ отправлен")
    # Notification()
