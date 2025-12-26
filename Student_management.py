students = []

def add_student(name, marks):
    student = {
        "name": name,
        "marks": marks,
        "result": "Pass" if marks >= 40 else "Fail"
    }
    students.append(student)

def display_students():
    print("\nStudent Records:")
    for s in students:
        print(f"Name: {s['name']}, Marks: {s['marks']}, Result: {s['result']}")

def save_to_file():
    with open("students.txt", "w") as file:
        for s in students:
            file.write(f"{s['name']},{s['marks']},{s['result']}\n")
    print("\nData saved to file successfully.")

def average_marks():
    if not students:
        return 0
    total = sum(s['marks'] for s in students)
    return total / len(students)

# Sample Data
add_student("Amit", 78)
add_student("Rohit", 35)
add_student("Neha", 88)

display_students()
print("\nAverage Marks:", average_marks())
save_to_file()
