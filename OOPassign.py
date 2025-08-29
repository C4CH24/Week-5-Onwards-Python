#Assignment 1: Design Your Own Class! 🏗️
#Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
#Add attributes and methods to bring the class to life!
#Use constructors to initialize each object with unique values.
#Add an inheritance layer to explore polymorphism or encapsulation.
#Activity 2: Polymorphism Challenge! 🎭

#Create a program that includes animals or vehicles with the same action (like move()). However, make each class define move() differently (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️).


#Assignment 1.
class Superhero:
    def __init__(self, name, secret_identity, planet):
        self.name = name
        self.secret_identity = secret_identity
        self.planet = planet
    
    def introduce(self):
        return f"I am {self.name}, also known as {self.secret_identity} from {self.planet}"

class Superman(Superhero):
    def __init__(self, secret_identity="Clark Kent", power_level=100):
        super().__init__("Superman", secret_identity, "Krypton")
        self.power_level = power_level
        self.abilities = ["Flight", "Super Strength", "Heat Vision", "X-Ray Vision"]
    
    def use_power(self, power_name):
        if power_name in self.abilities:
            return f"{self.name} uses {power_name}! 💥"
        return f"{self.name} doesn't have that power!"
    
    def describe(self):
        return f"{self.introduce()} with power level {self.power_level}%"

# Create Superman instance
hero = Superman("Clark Kent")
print(hero.describe())
print(hero.use_power("Flight"))
print(hero.use_power("Teleportation"))  # Power he doesn't have

#Assignment 2.
class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        return "Driving on the road! 🚗"

class Airplane(Vehicle):
    def move(self):
        return "Flying in the sky! ✈️"

class Boat(Vehicle):
    def move(self):
        return "Sailing on water! ⛵"

# Demonstrate polymorphism
vehicles = [Car(), Airplane(), Boat()]

for vehicle in vehicles:
    print(vehicle.move())