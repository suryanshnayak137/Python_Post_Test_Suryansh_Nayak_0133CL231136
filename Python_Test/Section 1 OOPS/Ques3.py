from abc import ABC, abstractmethod
 
class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
 
    @abstractmethod
    def receipt(self):
        pass
 
class GPay(Payment):
    def pay(self):
        print("Payment done via GPay")
 
    def receipt(self):
        print("GPay receipt generated")
 
class CreditCard(Payment):
    def pay(self):
        print("Payment done via Credit Card")
 
    def receipt(self):
        print("Credit Card receipt generated")
 
 
g = GPay()
g.pay()
g.receipt()
 
c = CreditCard()
c.pay()
c.receipt()