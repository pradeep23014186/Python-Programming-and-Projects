class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"My name is {self.name}"

class Student(Person):
    def __init__(self, name, department):
        super().__init__(name)
        self.department = department

    def details(self):
        return f"{self.introduce()} and I study {self.department}"

student = Student(input("Name: "), input("Department: "))
print(student.details())
