class components:
    def __init__(self,eid , ename, esalary, ecompany):
        self.eid = eid
        self.ename = ename
        self.esalary = esalary
        self.ecompany = ecompany
    def work(self):
        print(f'{self.ename} is working.')
    def project(self):
        print(f'{self.ename} is working on a project')
    def intro(self):
        print(f'Employee Name: {self.ename}, Employee id: {self.eid}, Salary: {self.esalary}, Company: {self.ecompany}')
c1 = components(213,'john',211356,'Dell')
c1.work()
c1.project()
c1.intro()
c2 = components(133,'Harvey',431576,'Dell')
c2.work()
c2.project()
c2.intro()
c3 = components(653,'Mark',134775,'Dell')
c3.work()
c3.project()
c3.intro()