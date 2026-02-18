# One class inherits the property of another class and that class inherits the property of another class 
class Electric:
    def charge(self):
        print("The electric car is charging")
class Engine(Electric):
    def fuel(self):
        print("Refueiling the car")
class Hybrid(Engine):
    def hybrid(self):
        print("Car can run both on battery and fuel")
h = Hybrid()
h.charge() 
h.fuel() 
h.hybrid() 