class soft_dev:
    ecompany="Microsoft"
    def __init__(self,eid,ename,edept):
        self.eid=eid
        self.ename=ename
        self.edept=edept
    def intro(self):
        print(f'ID: {self.eid}, Name: {self.ename}, Department: {self.edept}')
    def software_skills(self):
        print("HTMl, CSS, JS, JAVA")
    def coding(self):
        print("He is good at coding.")
sd = soft_dev(101,'Subham','CSE')
sd.intro()
sd.software_skills()
sd.coding()



class soft_test:
    ecompany="Intel"
    def __init__(self,eid,ename,edept):
        self.eid=eid
        self.ename=ename
        self.edept=edept
    def intro(self):
        print(f'ID: {self.eid}, Name: {self.ename}, Department: {self.edept}')
    def software_skills(self):
        print("XYZ, XYZ, XYZ, XYZ")
    def debugging(self):
        print("He is good at debugging.")
st = soft_test(203,'John','CSE')
st.intro()
st.software_skills()
st.debugging()