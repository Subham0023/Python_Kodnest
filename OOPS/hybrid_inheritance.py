# a inheritance which is a combination of different types of inheritance

class Vehicle:
    def start(self):
        print("The car has started.")
class Car(Vehicle):
    def honk(self):
        print("The car is honking.")
class Elelctric:
    def charge(self):
        print("The car is charging.")
class Electric_car(Car,Elelctric):
    def drive(self):
        print("The car is driving silently.")
c = Car()
c.start()
c.honk()\

e = Electric_car()
e.start()
e.charge()
e.drive()