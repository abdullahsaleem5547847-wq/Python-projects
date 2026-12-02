#  challenge/bonus features  
class Car:
    def __init__(self, brand, color, model, year):
        self.brand = brand
        self.color = color
        self.model = model
        self.year = year
        self.is_running = False

    def start(self):
        if self.is_running:
            print(f"The {self.brand} is already running.")
        else:
            self.is_running = True
            print(f"The {self.brand} starts. Vroom vroom!")

    def stop(self):
        if self.is_running:
            self.is_running = False
            print(f"The {self.brand} engine is turned off.")
        else:
            print(f"The {self.brand} is already off.")

    def __str__(self):
        return f"A {self.color} {self.brand}, Model: {self.model}, Year: {self.year}"

    def drive(self, distance):
        if self.is_running:
            print(f"Driving {distance} miles.")
        else:
            print("Please start the car first.")


# Create car objects
my_car = Car("Toyota", "blue", "Corolla", 2024)
your_car = Car("Ford", "red", "Mustang", 2023)

# Display car details
print(my_car)
print(your_car)

# Test car methods
my_car.start()
my_car.drive(50)
my_car.stop()
my_car.drive(20)