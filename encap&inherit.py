#Create a class Student to manage a student's marks.
class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks
    def update_marks(self, marks):
        self.__marks = marks
        print("After updating:")
    def display_details(self):
        print(f"{self.__name} your mark is {self.__marks}")
s1 = Student("Arun", 85)
s1.display_details()
s1.update_marks(95)
s1.display_details()
s1.__marks = 100
print("After direct modification:")
s1.display_details()
    

#Create a Python program based on the following requirements
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def display_vehicle(self):
        print("Brand Name:", self.brand)
        print("Model Name:", self.model)
class Car(Vehicle):
    def __init__(self, brand, model, fuel, seats):
        super().__init__(brand, model)
        self.fuel = fuel
        self.seats = seats
    def display_car(self):
        self.display_vehicle()
        print("Fuel Type:", self.fuel)
        print("Number of Seats:", self.seats)
class Bike(Vehicle):
    def __init__(self, brand, model, engine, mileage):
        super().__init__(brand, model)
        self.engine = engine
        self.mileage = mileage
    def display_bike(self):
        self.display_vehicle()
        print("Engine Capacity:", self.engine)
        print("Mileage:", self.mileage)
c1 = Car("Hyundai", "i20", "Petrol", 5)
print("Car Details:")
c1.display_car()
print()
b1 = Bike("Royal Enfield", "Classic 350", "350cc", "35 km/l")
print("Bike Details:")
b1.display_bike()