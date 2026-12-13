#Employee Management
from abc import ABC, abstractmethod
class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass
class FullTimeEmployee(Employee):
    def calculate_salary(self):
        salary = 30000
        print("Full Time Employee Salary:", salary)
class PartTimeEmployee(Employee):
    def calculate_salary(self):
        hours = 5
        rate = 200
        salary = hours * rate
        print("Part Time Employee Salary:", salary)

e1 = FullTimeEmployee()
e1.calculate_salary()
e2 = PartTimeEmployee()
e2.calculate_salary()



#Online Payment System
from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def make_payment(self):
        pass
class UPI(Payment):
    def make_payment(self):
        print("Payment through UPI")
class CreditCard(Payment):
    def make_payment(self):
        print("Payment through Credit Card")
class NetBanking(Payment):
    def make_payment(self):
        print("Payment through Net Banking")
p1 = UPI()
p1.make_payment()
p2 = CreditCard()
p2.make_payment()
p3 = NetBanking()
p3.make_payment()


#Online Food Delivery
class Delivery:
    def delivery_time(self):
        print("Delivery time is 60 minutes")
class NormalDelivery(Delivery):
    def delivery_time(self):
        print("Normal Delivery takes 60 minutes")
class ExpressDelivery(Delivery):
    def delivery_time(self):
        print("Express Delivery takes 30 minutes")
d1 = NormalDelivery()
d1.delivery_time()
d2 = ExpressDelivery()
d2.delivery_time()


#Electricity Bill (Inheritance and Method Overriding)
class Electricity:
    def calculate_bill(self, units):
        print("Electricity Bill")
class Domestic(Electricity):
    def calculate_bill(self, units):
        bill = units * 5
        print("Domestic Bill:", bill)
class Commercial(Electricity):
    def calculate_bill(self, units):
        bill = units * 10
        print("Commercial Bill:", bill)
d1 = Domestic()
d1.calculate_bill(100)
c1 = Commercial()
c1.calculate_bill(100)


