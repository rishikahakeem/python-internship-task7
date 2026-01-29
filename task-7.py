
import json
student_records = {
    "101": {
        "name": "sindhu",
        "age": 20,
        "course": "B.Tech",
        "marks": 85
    },
    "102": {
        "name": "manish",
        "age": 21,
        "course": "B.Tech",
        "marks": 90
    }
}
print("Student IDs:", student_records.keys())
print("Student Details:", student_records.values())
student_records["101"]["marks"] = 88     
del student_records["102"]               
print("\nStudent Records:")
for student_id, details in student_records.items():
    print(f"ID: {student_id}")
    for key, value in details.items():
        print(f"  {key}: {value}")
json_data = json.dumps(student_records, indent=4)
with open("students.json", "w") as file:
    file.write(json_data)
with open("students.json", "r") as file:
    data_from_file = json.load(file)
print("\nFormatted Output from JSON File:")
for student_id, details in data_from_file.items():
    print(f"\nStudent ID: {student_id}")
    print(f"Name   : {details['name']}")
    print(f"Age    : {details['age']}")
    print(f"Course : {details['course']}")
    print(f"Marks  : {details['marks']}")
