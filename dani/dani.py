#Single
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def show_role(self):
        print(f"{self.name} is a student")

stud = Student("Daniela")
print("Name:", stud.name)
stud.show_role()

#Multiple
class Person:
    def __init__(self, name):
        self.name = name

class Payment:
    def __init__(self, amount):
        self.amount = amount

class Student(Person, Payment):
    def __init__(self, name, amount):
        Person.__init__(self, name)
        Payment.__init__(self, amount)

    def details(self):
        print(f"{self.name}, received, {self.amount}")

stud = Student("Daniela", 200)
stud.details()

#
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def show_student_role(self):
        print(f"{self.name} is a Student.")

class VicePres(Student):
    def __init__(self, name, organization):
        super().__init__(name)
        self.organization = organization

    def show_vp_role(self):
        print(f"{self.name} is the Vice Pres. of the {self.organization}")

daniela = VicePres("Daniela", "SITE Organization")
daniela.show_student_role()
daniela.show_vp_role()


#Hierarchy
class Person:
    def __init__(self, name):
        self.name = name

class Employee(Person):
    def role(self):
        print(f"{self.name} works as an employee")

class Intern(Person):
    def role(self):
        print(f"{self.name} is an intern")

emp = Employee("Daniela")
emp.role()

intern = Intern("Daniela")
intern.role()



#Hybrid

class Person:
    def __init__(self, name):
        self.name = name

class Employee(Person):
    def role(self):
        print(f"{self.name} is an employee")

class Project:
    def __init__(self, project_name):
        self.project_name = project_name

class TeamLead(Employee, Project):  # Hybrid Inheritance
    def __init__(self, name, project_name):
        Employee.__init__(self, name)
        Project.__init__(self, project_name)

    def details(self):
        self.role()
        print(f"{self.name} leads project: {self.project_name}")

lead = TeamLead("Daniela", "AI Development")
lead.details()