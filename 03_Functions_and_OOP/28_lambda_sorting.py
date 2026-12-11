students = [("Anu", 82), ("Bala", 91), ("Charan", 76)]
students.sort(key=lambda item: item[1], reverse=True)
for student in students:
    print(student)
