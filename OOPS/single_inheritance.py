class Vehicle:
    def start(self):
        print("The car has started")
class Car(Vehicle):
    def honk(self):
        print("The car is honking")
c = Car()
c.start()
c.honk()