class Car:
    def __init__(self, model, price):
        self.model = model
        self.price = price
        self.available = True


class Client:
    def __init__(self, name):
        self.name = name


class RentService:
    def __init__(self):
        self.cars = []
        self.cash = 0

    def add_car(self, car):
        self.cars.append(car)

    def show(self):
        for i, c in enumerate(self.cars):
            print(i, c.model, c.price, "Bo‘sh" if c.available else "Band")

    def rent(self, index, days):
        car = self.cars[index]
        if car.available:
            car.available = False
            cost = car.price * days
            self.cash += cost
            print("Ijaraga berildi:", cost)
        else:
            print("Mashina band")

    def return_car(self, index):
        self.cars[index].available = True


rent = RentService()
rent.add_car(Car("Malibu", 500000))
rent.add_car(Car("Gentra", 300000))

rent.show()
rent.rent(0, 3)
rent.return_car(0)
