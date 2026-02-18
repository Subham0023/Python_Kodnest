class Software:
    def __init__(self,eid,ename,edept,ecompany):
        self.eid=eid
        self.ename=ename
        self.edept=edept
        self.ecompany=ecompany
    def intro(self):
        print(f'ID: {self.eid}, Name: {self.ename}, Department: {self.edept}, Company: {self.ecompany}')
    def software_skills(self):
        print("HTMl, CSS, JS, JAVA")

class soft_dev(Software):
    
    def coding(self):
        print("He is good at coding.")


class soft_test(Software):

    def debugging(self):
        print("He is good at debugging.")

st = soft_test(203,'John','CSE','Microsoft')
st.intro()
st.software_skills()
st.debugging()

sd = soft_dev(101,'Subham','CSE','Microsoft')
sd.intro()
sd.software_skills()
sd.coding()