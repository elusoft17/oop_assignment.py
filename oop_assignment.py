# oop_assignment.py

# Activity 1: Design Your Own Class

class Smartphone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def call(self, number):
        print(f"Calling {number} from {self.brand} {self.model}.")

    def send_message(self, number, message):
        print(f"Sending message to {number}: {message}")

# Inheritance example: A special Smartphone with extra features
class SmartphonePro(Smartphone):
    def __init__(self, brand, model, price, camera_megapixels):
        super().__init__(brand, model, price)
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        print(f"Taking a photo with {self.camera_megapixels} MP camera.")

# Activity 2: Polymorphism Challenge

class Vehicle:
    def move(self):
        pass  # Generic move method

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

# Testing the classes

print("=== Activity 1: Smartphone ===")
phone1 = Smartphone("Apple", "iPhone 14", 999)
phone1.call("+123456789")
phone1.send_message("+123456789", "Hello, this is Eleni!")

phone2 = SmartphonePro("Samsung", "Galaxy S23 Ultra", 1200, 108)
phone2.call("+987654321")
phone2.take_photo()

print("\n=== Activity 2: Polymorphism ===")
vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()