#parent claas
class Person:
    def __init__(self,name,address):
        self.name = name
        self.address = address
        #self.idno = idno
    #method-display details
    def display(self):
        print(self.name)
        print(self.address)
        #print(self.idno)
#child class
class Employee(Person):
    def __init__(self, name, address, salary):
        super().__init__(name, address)
        self.salary = salary
#object-execute the class methods
name = input("Enter your name: ")
address = input("Enter your address: ")
salary= input("Salary: ")
emp = Employee(name,address,salary)
emp.display