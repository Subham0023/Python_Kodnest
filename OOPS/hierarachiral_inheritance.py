# One parent two child class

class Appliance:
    def plug_in(self):
        print("The appliance is plugged in.")
class Washing_machine(Appliance):
    def wash_clothes(self):
        print("Clothes are being washed")
class Refrigerator(Appliance):
    def cool_food(self):
        print("The food is being cooled")

wm=Washing_machine()
wm.plug_in()
wm.wash_clothes()

r = Refrigerator()
r.plug_in()
r.cool_food()