class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def result(self):
        average = sum(self.marks) / len(self.marks)
        return "Pass" if average >= 40 else "Needs improvement"

name = input("Student name: ")
marks = list(map(float, input("Enter marks: ").split()))
student = Student(name, marks)
print(student.name, student.result())
