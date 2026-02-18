# ---------------------------------Without polymorphism or inheritance---------------------------------
# class Fighterrobo:
#     def talk(self):
#         print("Fighter Robo can talk.")
#     def walk(self):
#         print("Fighter Robo can walk.")
#     def charge(self):
#         print("Fighter Robo can charge.")
# class Teacherrobo:
#     def talk(self):
#         print("Teacher Robo can talk.")
#     def walk(self):
#         print("Teacher Robo can walk.")
#     def charge(self):
#         print("Teacher Robo can charge.")
# class Driverrobo:
#     def talk(self):
#         print("Driver robo can talk.")
#     def walk(self):
#         print("Driver robo can walk.")
#     def charge(self):
#         print("Driver Robo can charge.")

# fr = Fighterrobo()
# tr = Teacherrobo()
# dr = Driverrobo()

# fr.talk()
# fr.walk()
# fr.charge()

# tr.talk()
# tr.walk()
# tr.charge()

# dr.talk()
# dr.walk()
# dr.charge()

# ----------------------------------Using polymorphism--------------------------------------------

class Robo:
    def talk(self):
        print("Robo can talk.")
    def walk(self):
        print("Robo can walk.")
    def charge(self):
        print("Robo can charge.")
        
class Fighterrobo(Robo):
    pass
class Teacherrobo(Robo):
    pass
class Driverrobo(Robo):
    pass

# duck typing---------------------------
def access_robo(r):
    r.talk()
    r.walk()
    r.charge()

fr = Fighterrobo()
tr = Teacherrobo()
dr = Driverrobo()

access_robo(fr)
access_robo(tr)
access_robo(dr)

1:04:20