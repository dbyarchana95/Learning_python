class Employee:
    def __init__(self,fname,lname,email):
        self.fname = fname
        self.lname = lname
        self.email = email

    def greet_person(self):
        print("Hello, welcome to RCV Academy " + self.fname)

emp1 = Employee('Manish','Verma','mv@rcvacademy.com')
emp2 = Employee('Rama','Kumar','rk@rcvacademy.com')
print(emp1.fname)
print(emp2.fname)

emp1.greet_person()
emp2.greet_person()