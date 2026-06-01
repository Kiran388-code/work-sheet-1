class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f" {self.brand} {self.model} ({self.year})")

c1 = Car("Toyota", "Camry", 2020)
c1.display_info()