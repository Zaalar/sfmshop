from abc import ABC, abstractmethod

class Delivery(ABC):
    @abstractmethod
    def calculate_cost(self, distance: float) -> float:
        pass

class StandardDelivery(Delivery):
    def calculate_cost(self, distance):
        return distance * 10

class ExpressDelivery(Delivery):
    def calculate_cost(self, distance):
        return distance * 20

def process_delivery(delivery: Delivery, distance: float) -> float:
    return delivery.calculate_cost(distance)


if __name__ == "__main__":
    distance = 5.0

    standard = StandardDelivery()
    express = ExpressDelivery()

    print(f"Standard: {process_delivery(standard, distance)}")
    print(f"Express:  {process_delivery(express, distance)}")