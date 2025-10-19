# car_oop.py

# -------------------------------
# OOP Example: Car and ElectricCar
# Author: Your Name
# Created: 2025-10-19
# Description: Demonstrates basic Object-Oriented Programming concepts in Python
# including Classes, Inheritance, and Polymorphism.
# -------------------------------

# 📘 Class and Object
class Car:
    """
    Represents a generic car with a brand and model.
    """
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display(self):
        """
        Displays car brand and model.
        """
        print(f"Car brand: {self.brand}, Car model: {self.model}")


# 📘 Inheritance
class ElectricCar(Car):
    """
    Represents an electric car, inherits from Car.
    Adds a battery capacity attribute.
    """
    def __init__(self, brand, model, battery):
        # Call the constructor of the parent class (Car)
        super().__init__(brand, model)
        self.battery = battery

    def display_battery(self):
        """
        Displays the battery capacity.
        """
        print(f"Car battery: {self.battery} KWh")


# 📘 Polymorphism
def Car_info(obj):
    """
    Accepts a car object and calls its display method.
    Demonstrates polymorphism.
    """
    obj.display()


# ✅ Object Creation
car1 = Car("Toyota", "Innova")                         # Standard car
car2 = ElectricCar("Tesla", "Model S", 100)            # Electric car

# ✅ Method Calls
car1.display()                                         # Display info for regular car
car2.display()                                         # Inherited display method
car2.display_battery()                                 # ElectricCar-specific method

# ✅ Polymorphism in action
Car_info(car1)                                         # Calls display() of Car
Car_info(car2)                                         # Calls display() of ElectricCar
