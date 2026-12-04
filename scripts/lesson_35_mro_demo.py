# Файл scripts/lesson_35_mro_demo.py
class Payment:
    def process(self):
        print("Payment.process()")

class Loggable:
    def log(self):
        print("Loggable.log()")

class CardPayment(Payment, Loggable):
    def process(self):
        print("CardPayment.process()")
        super().process()
        super().log()

if __name__ == "__main__":
    card = CardPayment()
    print(CardPayment.mro())
    card.process()