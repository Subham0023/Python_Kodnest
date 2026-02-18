class components:
    #Class Attribute(To access this we need to call using class name)
    ecompany = 'Dell'
    def __init__(self,eid , ename, esalary):
        #Instance attirubte(for this we need to create object to access it)
        self.eid = eid
        self.ename = ename
        self.esalary = esalary
        
    def work(self):
        print(f'{self.ename} is working.')
    def project(self):
        print(f'{self.ename} is working on a project')
    def intro(self):
        print(f'Employee Name: {self.ename}, Employee id: {self.eid}, Salary: {self.esalary}, Company: {components.ecompany}')
    #static method(can be accessed using class name or reference variable)
    @staticmethod
    def trip():
        #no self is required for static class
        print("Going for a trip")

    #class Method
    @classmethod
    def new_name(cls,new_cname):
        cls.ecompany = new_cname


c1 = components(213,'john',211356)
c1.work()
c1.project()
c1.intro()
c1.trip()
c1.new_name('Intel')
c2 = components(133,'Harvey',431576)
c2.work()
c2.project()
c2.intro()
components.new_name('Microsoft')
c3 = components(653,'Mark',134775)
c3.work()
c3.project()
c3.intro()
components.trip()