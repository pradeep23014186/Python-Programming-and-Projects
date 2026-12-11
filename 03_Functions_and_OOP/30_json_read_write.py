import json

student = {"name": "Arun", "department": "AI and Data Science", "year": 4}
with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

with open("student.json", "r", encoding="utf-8") as file:
    loaded = json.load(file)
print(loaded)
