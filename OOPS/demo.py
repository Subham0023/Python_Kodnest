class Fresher:
    #dunder (double underscore) init function
    #Constructor
    def __init__(self):
        self.name='Subham'
        self.skills='Full Stack Development'
        self.address='Blr'
        self.yop=2024
        self.cgpa=7.53

#self is just like this keyword from java
#Object creation in python
fresher_obj = Fresher()

print("Name:",fresher_obj.name)
print("skills:",fresher_obj.skills)
print("address:",fresher_obj.address)
print("yop:",fresher_obj.yop)
print("cgpa:",fresher_obj.cgpa)