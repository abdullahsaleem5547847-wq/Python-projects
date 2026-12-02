from abc import ABC, abstractmethod

class Bank(ABC):
    @abstractmethod
    def security(self):
        pass

class App(Bank):
    def security(self):
        print("security applied")

class website(Bank):
    def security(self):
        print("security applied")

    def db(self):
        pass
#b1=Bank()
a1=App()
a1.security()
w1=website()                


#Task 

from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    """Abstract contract shared by all payment methods."""

    def __init__(self, currency="USD"):
        self.currency = currency

    @staticmethod
    def _validate_amount(amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("amount must be a number")
        if amount < 0:
            raise ValueError("amount cannot be negative")

    def _format_amount(self, amount):
        self._validate_amount(amount)
        return f"{amount:.2f} {self.currency}"

    @abstractmethod
    def pay(self, amount):
        """Process a payment."""
        raise NotImplementedError

    @abstractmethod
    def refund(self, amount):
        """Process a refund."""
        raise NotImplementedError


class CreditCard(PaymentMethod):
    def pay(self, amount):
        print(f"Paid {self._format_amount(amount)} using Credit Card")

    def refund(self, amount):
        print(f"Refunded {self._format_amount(amount)} to Credit Card")


class PayPal(PaymentMethod):
    def pay(self, amount):
        print(f"Paid {self._format_amount(amount)} using PayPal")

    def refund(self, amount):
        print(f"Refunded {self._format_amount(amount)} to PayPal")


class Cash(PaymentMethod):
    def pay(self, amount):
        print(f"Paid {self._format_amount(amount)} using Cash")

    def refund(self, amount):
        print(f"Refunded {self._format_amount(amount)} in Cash")


# Test the payment methods
if __name__ == "__main__":
    methods = [CreditCard(), PayPal(), Cash()]

    for method in methods:
        method.pay(100)
        method.refund(25)
    