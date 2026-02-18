# where a  single class can derive the property of two class

class Electric:
    def charge(self):
        print("The electric car is charging")
class Engine:
    def fuel(self):
        print("Refueiling the car")
class Hybrid(Electric,Engine):
    def hybrid(self):
        print("Car can run both on battery and fuel")
h = Hybrid()
h.charge() 
h.fuel() 
h.hybrid() 